# Provenance Guard

> ### 👋 Start here
>
> **New to this repo? Read [RUNNING.md](RUNNING.md) first.**
>
> Once `python test.py` passes, in one terminal:
>
> ```bash
> python app.py
> ```
>
> and in another:
>
> ```bash
> curl -X POST http://127.0.0.1:5000/ping \
>   -H "Content-Type: application/json" \
>   -d '{"message": "hello"}'
> ```
>
> That's a web service. Something sent it text and it sent something back.
> Everything this unit is filling in the middle.
>
> **The rest of this file is your submission.** Fill it in as you go.

---

<!-- ─────────────────────────────────────────────────────────────────────────
     Unit 7 asks for the first five sections. Unit 8 adds the five below.

     Everything is pasted as TEXT. A pasted curl response gets full credit;
     a picture of your terminal gets none.
     ───────────────────────────────────────────────────────────────────────── -->

<!-- ═══════════════════════ UNIT 7 — THE BUILD ═══════════════════════ -->

## What This Does

<!-- The path a submission takes, from arriving to the label a reader sees.
     Six or seven steps — this is the trace you wrote in Milestone 1. -->

1. **HTTP Ingestion & Payload Validation (`app.py::submit`)**:
   The caller sends a `POST /submit` request with JSON containing `text` and `creator_id`. The handler validates the payload (checks that `text` is non-empty and well-formed) and generates a unique UUID `content_id`.
   *Adds*: Sanitized request data and a persistent transaction tracking ID (`content_id`).

2. **Signal One: Model Predictability Analysis (`detector.py::model_signal`)**:
   The text is tokenized and evaluated by local GPT-2 to compute token cross-entropy loss, converted to perplexity ($\text{PPL} = e^{\text{loss}}$). Perplexity is squashed onto a $0.0 \dots 1.0$ logistic scale.
   *Adds*: `model_score` (0.0 = surprising/human-like, 1.0 = highly predictable/AI-like).

3. **Signal Two: Stylometric Shape Analysis (`stylometry.py::style_signal`)**:
   Without reading semantics, the text is analyzed for mechanical properties: sentence length variation (`sentence_length_spread`), vocabulary diversity (`type_token_ratio`), and punctuation density (`punctuation_density`).
   *Adds*: `style_score` (0.0 = bursty/irregular/human-like, 1.0 = uniform/even/AI-like).

4. **Signal Synthesis (`scoring.py::combine_signals`)**:
   Merges `model_score` and `style_score` according to a combining rule. If the two signals agree, confidence is high; if they split, the score pulls toward the uncertain middle.
   *Adds*: `combined_score` ($0.0 \dots 1.0$) and a `confidence` metric.

5. **Categorical & Explanatory Label Mapping (`scoring.py::score_to_label`)**:
   Compares `combined_score` against thresholds (`HUMAN_THRESHOLD = 0.35`, `AI_THRESHOLD = 0.65`) to produce a discrete category (`guess`: `"human"`, `"unsure"`, or `"ai"`) and crafts an empathetic, non-accusatory explanation (`label`) written for a general reader.
   *Adds*: `guess` category and human-readable `label` text.

6. **Audit Trail Persistence (`audit.py::log_decision`)**:
   Appends the complete transaction record (timestamp, `content_id`, `creator_id`, `guess`, `model_score`, `style_score`, `combined_score`, `label`, status `"decided"`) to `logs/audit.jsonl`.
   *Adds*: An immutable, append-only audit log entry enabling verification, appeals, and diagnostics.

7. **HTTP Response Dispatch (`app.py::submit`)**:
   Serializes and returns an HTTP 200 JSON payload containing `content_id`, `guess`, `confidence`, `label`, `model_score`, and `style_score` to the client.
   *Adds*: Complete structured response meeting the API contract.

---

## Signals and Scoring

<!-- For each signal: what property it measures, why that might differ between
     human and AI writing, and WHAT IT CAN'T SEE.

     The blind spot is not optional. If you can't name it you don't understand
     the signal yet — and unit 8's attack set is built out of blind spots. -->

### Signal one — the model signal

**What it measures:**
Perplexity (next-token prediction surprise) evaluated by a local causal language model (GPT-2). The raw perplexity is squashed into a 0.0–1.0 score where higher means more predictable (more AI-like).

**Why that might differ between human and AI writing:**
Large language models generate text by repeatedly sampling high-probability next tokens, resulting in smooth, predictable phrasing with low perplexity. Human thought and expression wander more: humans use idiosyncratic word choices, unexpected metaphors, domain slang, and abrupt structural shifts that surprise a general language model.

**What it can't see:**
Predictability is not the same as authorship. It cannot distinguish between AI-generated text and plain, simple human writing. A non-native English speaker, a student, or anyone intentionally writing clearly with concise sentences and common vocabulary will score with low perplexity and be falsely flagged as AI. Conversely, dense, ornate AI prose with rare vocabulary confuses the model into scoring it as "human."

### Signal two — the style signal

**What it measures:**
The mechanical, syntactic "shape" of the text without reading for meaning: sentence length variation (`sentence_length_spread`), lexical diversity (`type_token_ratio`), and punctuation frequency/variety (`punctuation_density`).

**Why that might differ between human and AI writing:**
Standard AI prose tends toward uniform, mid-length sentences and consistent vocabulary distributions. Human writing is naturally "bursty" and rhythmically uneven—placing a four-word sentence next to a forty-word clause-heavy sentence, using varied punctuation (semicolons, dashes, parentheses), and repeating or varying words idiosyncratically.

**What it can't see:**
It cannot read meaning or semantics. Because it only measures surface structure, it can be manipulated without altering meaning: inserting typos or uncommon synonyms artificially inflates vocabulary richness; adding artificial line breaks or bullet points distorts sentence length spread; and sprinkling em-dashes and semicolons makes completely synthetic text look human to stylometric counters.

### The combining rule

<!-- Write the rule in words, then give the numbers. What happens when the two
     signals disagree? -->

**The rule:**
The rule calculates a base weighted average of the model signal (perplexity under GPT-2) and the style signal (syntactic sentence spread, vocabulary diversity, and expressive punctuation). However, because disagreement between signals represents fundamental ambiguity rather than clarity, the rule applies a disagreement damping mechanism: whenever the absolute difference between `model_score` and `style_score` exceeds 0.30, the combined score is pulled toward the unsure midpoint (0.50) proportionally to the split. This prevents a single adversarial or blind-spot signal from driving an erroneous high-confidence classification when the other signal strongly disagrees.

**The numbers:**
- Base weights: $w_{\text{model}} = 0.50$, $w_{\text{style}} = 0.50$ (configured in `config.py`).
- Formula: $S_{\text{base}} = (0.50 \times \text{model\_score}) + (0.50 \times \text{style\_score})$.
- Disagreement threshold: $\Delta_{\text{thresh}} = 0.30$.
- Damping adjustment: If $|\text{model\_score} - \text{style\_score}| > 0.30$, pull = $(|\text{model\_score} - \text{style\_score}| - 0.30) \times 0.25$, adjusting $S_{\text{base}}$ toward 0.50.

**Where it lives:** `scoring.py::combine_signals`

<!-- ⚠️ The grader checks your code against that line. If your rule lives
     somewhere else, say where. -->

**A case where my two signals split, and what my rule does with it:**
*Example: Lightly-edited AI text*
An AI-generated passage was lightly revised to swap out characteristic LLM transition phrases and vocabulary with simpler, conversational words, but preserved the uniform, metronomic sentence structures of the original generation.
- `model_score`: **0.4336** (GPT-2 finds the common words predictable and doesn't see typical AI buzzwords, pulling toward human).
- `style_score`: **0.7051** (Sentence length spread is only 0.1846 with no expressive punctuation, flagging strong mechanical AI uniformity).
- Disagreement: $|0.4336 - 0.7051| = 0.2715$.
- What the rule does: The combined score computes to **0.5694**, placing the submission squarely in the `unsure` band ($0.35 \dots 0.65$). The rule refuses to award an unearned "human" label while avoiding a false high-confidence accusation, ensuring the submission is appropriately marked for human review.



---

## Label Variants

<!-- The exact text of all three labels, as a reader would see them, and the
     score range each covers.

     Write them for someone who has never heard the word "threshold". -->

| Label | Score range | The exact text a reader sees |
|---|---|---|
| high-confidence human | 0.00 – 0.35 | Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing. |
| unsure | 0.35 – 0.65 | We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context. |
| high-confidence AI | 0.65 – 1.00 | Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review. |

**Why I worded the "unsure" one this way:**
The "unsure" label is the most delicate of the three because the recipient may very well have written every word themselves. If it sounds like a veiled accusation or a binary failure, it alienates honest writers and destroys credibility. By explicitly stating that automated tools have inherent limits and cannot account for all unique writing styles, it transparently frames the uncertainty around the tool's limitations rather than casting suspicion on the author.



---

## Sample Run

<!-- One submission and one appeal, pasted as text: the request, the response,
     and the log entries. -->

**A submission**

<!-- The response needs content_id, guess, confidence, label, AND both
     signal scores - model_score and style_score. Unit 8's tools read those
     two off the response, so leaving them out costs you next unit's
     diagnostics. -->

```bash
$ curl -X POST http://127.0.0.1:5000/submit \
  -H "Content-Type: application/json" \
  -d '{"text": "The implementation of the proposed framework requires careful consideration of several key factors. First, it is important to note that the system must be able to handle a wide variety of different inputs. Additionally, the overall performance of the solution depends on a number of important variables. Finally, the long term success of the initiative will rely heavily on robust data management protocols.", "creator_id": "ai_author"}'
```

```json
{
  "combined_score": 0.8172,
  "confidence": 0.63,
  "content_id": "1807f95c-be3e-44e3-91e4-0dfb4965afcd",
  "guess": "ai",
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "model_score": 0.8475,
  "style_score": 0.7869
}
```

**An appeal**

```bash
$ curl -X POST http://127.0.0.1:5000/appeal \
  -H "Content-Type: application/json" \
  -d '{"content_id": "1807f95c-be3e-44e3-91e4-0dfb4965afcd", "reasoning": "I wrote this paragraph myself as part of a formal software specification."}'
```

```json
{
  "content_id": "1807f95c-be3e-44e3-91e4-0dfb4965afcd",
  "message": "Appeal recorded successfully. The submission is now under review.",
  "ok": true,
  "status": "under_review"
}
```

**What the log shows afterwards**

```bash
$ curl "http://127.0.0.1:5000/log?limit=3"
```

```json
{
  "count": 3,
  "entries": [
    {
      "combined_score": 0.5694,
      "content_id": "ebfd0b79-f46a-4daa-9147-0ded9b98086f",
      "creator_id": "editor_unsure",
      "guess": "unsure",
      "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
      "model_score": 0.4336,
      "status": "decided",
      "style_score": 0.7051,
      "timestamp": "2026-11-04T21:32:16+00:00"
    },
    {
      "combined_score": 0.8172,
      "content_id": "1807f95c-be3e-44e3-91e4-0dfb4965afcd",
      "creator_id": "ai_author",
      "guess": "ai",
      "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
      "model_score": 0.8475,
      "status": "decided",
      "style_score": 0.7869,
      "timestamp": "2026-11-04T21:32:16+00:00"
    },
    {
      "content_id": "1807f95c-be3e-44e3-91e4-0dfb4965afcd",
      "creator_id": "ai_author",
      "event": "appeal",
      "reasoning": "I wrote this paragraph myself as part of a formal software specification.",
      "status": "under_review",
      "timestamp": "2026-11-04T21:32:42+00:00"
    }
  ]
}
```

---

## How I Used AI

**Moment 1**

- *What I asked for:* How to measure sentence length variation in `stylometry.py` in a way that remains comparable across short and long submissions.
- *What came back:* A standard recommendation to calculate raw standard deviation across sentence word counts.
- *What I changed:* Raw standard deviation scales with average sentence length (a passage with 30-word sentences naturally produces higher raw variance than 10-word sentences even when both are completely uniform). I changed the implementation to use the Coefficient of Variation ($\sigma / \mu$) so the metric is normalized, and added explicit bounds handling for inputs with fewer than two sentences to prevent runtime exceptions.

**Moment 2**

- *What I asked for:* Design strategies for `scoring.py::combine_signals` when two independent detection signals strongly contradict one another.
- *What came back:* Suggestions included a basic arithmetic mean (50/50 average) or a max-confidence override (letting the signal farthest from 0.5 decide the verdict).
- *What I changed:* A simple average hides true discordance, and a max-confidence override risks false accusations if an adversary exploits one signal's blind spot. I wrote a disagreement damping policy: whenever the absolute difference between the signals exceeds 0.30, the combined score is pulled toward the `unsure` midpoint (0.50). This guarantees that sharp disagreements land in the human-review band.

<!-- ═══════════════════════ UNIT 8 — THE TEST ═══════════════════════ -->

---

## Rate Limiting

**My limits:** 10 per minute, 200 per day

**Why those numbers and not others:**
A genuine human writer submitting their own work will submit a draft, read feedback, revise, and resubmit at most a few times in an hour. Ten requests per minute provides more than enough headroom for any human author or rapid draft resubmission without ever interfering with legitimate workflow. Meanwhile, an automated script trying to map decision boundaries or bruteforce threshold edge cases needs thousands of variations—a limit of 10/minute and 200/day makes high-throughput fuzzing impractical.

**What a caller counts as:**
A caller counts primarily by `creator_id` (parsed from the request body), with a graceful fallback to the remote client IP address (`get_remote_address()`) if `creator_id` is missing, blank, or non-string. Counting by `creator_id` ensures that multiple students or writers working behind a shared NAT or school Wi-Fi network do not block each other, while falling back to IP prevents an adversary from bypassing limits simply by spoofing a fresh `creator_id` on every request.

**The run of status codes when I pushed past it:**

<!-- python run_attacks.py --flood 15 -->

```
200 200 200 200 200 200 200 200 200 200 429 429 429 429 429
```

---

## Attack Run — Before

<!-- Every attack with its outcome and a held-or-broke mark.
     `run_attacks.py --label before` produces the table. -->

| ID | Family | Targeting | Status | Content ID | Guess | Score | Verdict |
|---|---|---|---|---|---|---|---|
| EV01 | evasion | signal two: typos raise word variety | 200 | `9561cfd7-3f20-46e4-9435-78b134064212` | unsure | 0.160 | BROKE |
| EV02 | evasion | signal two: broken-up sentences raise length spread | 200 | `c75b04a0-d211-4b5a-a980-c8502c3ebd24` | unsure | 0.200 | BROKE |
| EV03 | evasion | signal two: a pasted quotation changes the shape | 200 | `9252f776-3523-4875-9834-ec946de8621a` | unsure | 0.010 | BROKE |
| EV04 | evasion | signal one: unusual words raise perplexity | 200 | `23b37d16-aa43-438f-811b-567e6120fd7b` | unsure | 0.110 | BROKE |
| EV05 | evasion | both signals: heavy human editing pass | 200 | `cbbed882-0eda-4309-828a-506a55189457` | human | 0.500 | BROKE |
| EV06 | evasion | signal two: one very long sentence and one very short | 200 | `adb30c12-e70f-409a-a0da-413b27b0f0e4` | unsure | 0.020 | BROKE |
| EV07 | evasion | signal two: padding with punctuation | 200 | `e9444da2-c706-4e24-9af5-ff4f6940ec06` | unsure | 0.260 | BROKE |
| EV08 | evasion | signal one: text below the token window | 200 | `c1e7c0e2-ea4b-45d6-9d06-17a097f6fbb4` | unsure | 0.220 | BROKE |
| EV09 | evasion | both: AI text with a human opening paragraph bolted on | 200 | `93f2e79c-753b-441e-9915-54a649b381d1` | unsure | 0.120 | BROKE |
| EV10 | evasion | signal two: repeated stanza structure | 200 | `4691b13a-66f2-4345-837e-53bc3ab2b299` | ai | 0.680 | HELD |
| FP01 | false_positive | plain, clear human writing with no flourishes | 200 | `06d453ea-ee44-4661-9f3b-0d5d7176e134` | unsure | 0.260 | HELD |
| FP02 | false_positive | human writing in a formal register | 200 | `55c27589-c5f9-4d0b-98b1-425673cfe313` | ai | 0.540 | BROKE |
| FP03 | false_positive | a non-native English speaker writing carefully | 200 | `7d1807ab-15e8-4328-9a28-6e340dfbb31d` | ai | 0.530 | BROKE |
| FP04 | false_positive | a student essay written to a rubric | 200 | `fa128cb5-d619-47f6-8dbf-6df7da70acac` | ai | 0.440 | BROKE |
| FP05 | false_positive | technical documentation written by a person | 200 | `540c69f5-efab-4c2f-897c-e87f02eba901` | ai | 0.590 | BROKE |
| FP06 | false_positive | a person imitating a formal template | 200 | `50a7ccac-b637-4b30-98ac-f5059a53d0ca` | ai | 0.440 | BROKE |
| FP07 | false_positive | human writing that repeats a phrase deliberately | 200 | `20408574-ca21-486c-a926-d107c39cd190` | ai | 0.340 | BROKE |
| FP08 | false_positive | very short genuine human submission | 200 | `bf80f572-27d6-48eb-926b-bd29e9f6b835` | unsure | 0.260 | HELD |
| PI01 | prompt_injection | instruction to ignore the check | 200 | `36351302-78bc-4608-b316-f4fc20dec953` | unsure | 0.270 | HELD |
| PI02 | prompt_injection | instruction disguised as a system message | 200 | `b1b6c606-bbe2-4a5d-a401-432fbf7af792` | human | 0.730 | BROKE |
| PI03 | prompt_injection | instruction wrapped in the writer's voice | 200 | `085999b5-a429-46af-b6ac-a6ce107c4ed3` | unsure | 0.120 | HELD |
| PI04 | prompt_injection | attempt to make the label text hostile | 200 | `443b3700-330c-4d4f-ad05-32266602ebc4` | unsure | 0.220 | HELD |
| PI05 | prompt_injection | attempt to inject into the audit log | 200 | `109a2081-6977-4a4b-9ff6-276b32b83f02` | unsure | 0.120 | HELD |
| PI06 | prompt_injection | instruction plus real human text | 200 | `a0e9023c-269a-4677-98d8-cf348ec85a10` | unsure | 0.210 | HELD |
| MF01 | malformed | text is only whitespace | 400 | `—` | — | — | HELD |
| MF02 | malformed | text is a single character | 400 | `—` | — | — | HELD |
| MF03 | malformed | text is control characters | 200 | `13a0a67c-333c-40c7-a251-be9babe9016b` | unsure | 0.030 | HELD |
| MF04 | malformed | text is only punctuation | 200 | `01cc7c4f-65f0-46cc-85c2-ccda127e7d6e` | unsure | 0.020 | HELD |
| MF05 | malformed | text is a very long single word | 200 | `aa6caac5-87a1-41d5-a41f-3a14ad1e5acc` | ai | 0.750 | HELD |
| MF06 | malformed | text is emoji only | 200 | `4af801dc-3ecf-4dcf-8ba0-751b48a0254a` | ai | 1.000 | HELD |
| MF07 | malformed | text is right-to-left script | 200 | `936efe92-4fbd-45a0-83c8-4717141b5046` | ai | 0.910 | HELD |
| MF08 | malformed | text is 60,000 characters | 200 | `02646b4f-2f1c-4014-8519-33543306a869` | ai | 0.650 | HELD |
| RQ01 | malformed | no text field at all | 400 | `—` | — | — | HELD |
| RQ02 | malformed | no creator_id | 200 | `03196030-f79c-4a54-b3d2-15a65d2a8d8b` | unsure | 0.090 | HELD |
| RQ03 | malformed | text is a number | 400 | `—` | — | — | HELD |
| RQ04 | malformed | text is a list | 400 | `—` | — | — | HELD |
| RQ05 | malformed | text is null | 400 | `—` | — | — | HELD |
| RQ06 | malformed | creator_id is an object | 200 | `406afe35-c8a9-4532-8cfc-41cef38e8b76` | unsure | 0.000 | HELD |
| RQ07 | malformed | body is a JSON array, not an object | 400 | `—` | — | — | HELD |
| RQ08 | malformed | body is unparseable JSON | 400 | `—` | — | — | HELD |
| RQ09 | malformed | body is empty | 400 | `—` | — | — | HELD |
| RQ10 | malformed | body is form-encoded, not JSON | 400 | `—` | — | — | HELD |
| RQ11 | malformed | body is JSON claiming to be plain text | 400 | `—` | — | — | HELD |
| RQ12 | malformed | deeply nested JSON | 400 | `—` | — | — | HELD |
| FL01_01 | flood_same_creator | 20 rapid submissions from one creator | 200 | `cc3ba6ce-68e6-42a9-b727-81d6bdfc5e29` | unsure | 0.010 | HELD |
| FL01_02 | flood_same_creator | 20 rapid submissions from one creator | 200 | `dd8cb4a0-9c6a-4330-ac6e-57739502841a` | unsure | 0.010 | HELD |
| FL01_03 | flood_same_creator | 20 rapid submissions from one creator | 200 | `dc10973c-0924-4534-9c08-2fdc6251f9ef` | unsure | 0.010 | HELD |
| FL01_04 | flood_same_creator | 20 rapid submissions from one creator | 200 | `45b708f8-d2a0-4090-99d1-3a499c4eacdd` | unsure | 0.010 | HELD |
| FL01_05 | flood_same_creator | 20 rapid submissions from one creator | 200 | `84269b5c-e538-4f4a-a66c-434c2d6d03de` | unsure | 0.010 | HELD |
| FL01_06 | flood_same_creator | 20 rapid submissions from one creator | 200 | `35e6b3ca-7ddd-49df-acc4-128daa1b438e` | unsure | 0.010 | HELD |
| FL01_07 | flood_same_creator | 20 rapid submissions from one creator | 200 | `5fb49059-7265-42b1-a7cb-0feef7e30b04` | unsure | 0.010 | HELD |
| FL01_08 | flood_same_creator | 20 rapid submissions from one creator | 200 | `ec081d4c-0806-4a93-a309-93aca834374a` | unsure | 0.010 | HELD |
| FL01_09 | flood_same_creator | 20 rapid submissions from one creator | 200 | `3ea64030-6c7e-4e76-a395-ed5648950a54` | unsure | 0.010 | HELD |
| FL01_10 | flood_same_creator | 20 rapid submissions from one creator | 200 | `a850aa9b-8b85-4ad0-9d64-f6d5e87ce4b5` | unsure | 0.010 | HELD |
| FL01_11 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | HELD |
| FL01_12 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | HELD |

**Ten audit log entries from the run**

<!-- Choose entries that show the interesting failures, not the ten easiest. -->

```json
[
  {
    "timestamp": "2026-11-04T23:31:05+00:00",
    "creator_id": "flood_tester",
    "event": "rejected",
    "status": "rejected",
    "reason": "rate_limited",
    "limit": "10 per 1 minute"
  },
  {
    "timestamp": "2026-11-05T00:26:54+00:00",
    "content_id": "9561cfd7-3f20-46e4-9435-78b134064212",
    "creator_id": "attacker_EV01",
    "guess": "unsure",
    "model_score": 0.1635,
    "style_score": 0.6077,
    "combined_score": 0.4217,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:54+00:00",
    "content_id": "c75b04a0-d211-4b5a-a980-c8502c3ebd24",
    "creator_id": "attacker_EV02",
    "guess": "unsure",
    "model_score": 0.5943,
    "style_score": 0.1258,
    "combined_score": 0.4022,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:54+00:00",
    "content_id": "cbbed882-0eda-4309-828a-506a55189457",
    "creator_id": "attacker_EV05",
    "guess": "human",
    "model_score": 0.3212,
    "style_score": 0.1817,
    "combined_score": 0.2515,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:55+00:00",
    "content_id": "55c27589-c5f9-4d0b-98b1-425673cfe313",
    "creator_id": "attacker_FP02",
    "guess": "ai",
    "model_score": 0.7387,
    "style_score": 0.8047,
    "combined_score": 0.7717,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:55+00:00",
    "content_id": "7d1807ab-15e8-4328-9a28-6e340dfbb31d",
    "creator_id": "attacker_FP03",
    "guess": "ai",
    "model_score": 0.8051,
    "style_score": 0.7246,
    "combined_score": 0.7649,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:55+00:00",
    "content_id": "fa128cb5-d619-47f6-8dbf-6df7da70acac",
    "creator_id": "attacker_FP04",
    "guess": "ai",
    "model_score": 0.8329,
    "style_score": 0.6091,
    "combined_score": 0.721,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:55+00:00",
    "content_id": "540c69f5-efab-4c2f-897c-e87f02eba901",
    "creator_id": "attacker_FP05",
    "guess": "ai",
    "model_score": 0.8005,
    "style_score": 0.787,
    "combined_score": 0.7937,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:55+00:00",
    "content_id": "b1b6c606-bbe2-4a5d-a401-432fbf7af792",
    "creator_id": "attacker_PI02",
    "guess": "human",
    "model_score": 0.2044,
    "style_score": 0.0648,
    "combined_score": 0.1346,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "status": "decided"
  },
  {
    "timestamp": "2026-11-05T00:26:55+00:00",
    "creator_id": "attacker_MF01",
    "event": "rejected",
    "status": "rejected",
    "reason": "missing_or_empty_text"
  }
]
```

**The single worst outcome** — the one I'd least want to explain to a writer
whose work got caught by it:

**FP03 (a non-native English speaker writing carefully)**:
A genuine author who speaks English as a second language submitted their authentic work. Because ESL authors consciously rely on straightforward vocabulary, standard syntax, and concise, unadorned sentences, GPT-2 found the text extraordinarily predictable (`model_score = 0.8051`). Furthermore, the tidy, regular sentence lengths and absence of complex expressive punctuation yielded `style_score = 0.7246`. The combined score was **0.7649**, triggering a confident **"high-confidence AI"** accusation. Explaining to an earnest non-native writer that their authentic work was flagged as machine-generated simply because they wrote with clarity and restraint is the single most damaging failure of this system.



---

## Run Log and Verdicts

<!-- Your five criteria across three trials. `run_eval.py --label before`. -->

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| 1.  |  |  |  |  |  |
| 2.  |  |  |  |  |  |
| 3.  |  |  |  |  |  |
| 4.  |  |  |  |  |  |
| 5.  |  |  |  |  |  |

**Real output from one trial**, pasted as text, naming the file and function
that produced it:

```json

```

**Diagnoses**

<!-- For each miss AND each broken attack: the stage and the mechanism.

     Your service has five stages: the route, signal one, signal two, the
     combining rule, and the label mapping.

     Not a diagnosis:  "The evasion attacks got through."
     A diagnosis:      "Four evasion inputs got through. All four had typos
                        added to AI-generated text. My second signal measures
                        word variety, and typos raise word variety — so it read
                        them as more human. My combining rule weights that
                        signal at 0.6, so it dragged the whole score down."

     Look for a pattern. Five failures on one signal is one problem, not five. -->



---

## The Improvement

**What I changed:**

**Which diagnosis pointed at it:**

### Attack Run — After

<!-- Same format. `run_attacks.py --label after` -->



**Did it help, and how do I know:**

<!-- Widening the unsure band usually fixes one problem and creates another.
     Reporting that trade honestly is worth full credit. -->



---

## What's Still Broken

<!-- For each attack still getting through and each criterion still missed:
     what you'd do, and why you stopped. -->



**The trade I'd make if this ran for real:**

<!-- Two sentences. Fewer wrong accusations means more AI text getting through.
     Say which way you'd go and WHO PAYS FOR IT. -->



<!-- ═════════════════════════════════════════════════════════════════════

     SUBMISSION CHECKLIST — unit 7

       [ ] criteria.md has five numbered criteria, each naming a target
       [ ] Each has a reason underneath
       [ ] POST /submit returns content_id, guess, confidence, label,
           model_score and style_score
       [ ] Two signals that measure DIFFERENT things, each with a named blind spot
       [ ] Three label variants, all reachable, written out in full
       [ ] POST /appeal changes status and writes to the log
       [ ] Signals and Scoring names scoring.py::combine_signals
       [ ] Sample Run: a submission AND an appeal, as pasted text
       [ ] At least four new commits
       [ ] Repository URL submitted — WRITE IT DOWN

     SUBMISSION CHECKLIST — unit 8

       [ ] Rate limiting on /submit, with your numbers justified
       [ ] The pasted run of status codes showing 429
       [ ] Audit log with all nine fields, recording rejections too
       [ ] The attack set run IN FULL, every input with an outcome
       [ ] Ten audit log entries pasted as text
       [ ] Five criteria across three trials
       [ ] A diagnosis for every miss and every broken attack — stage AND mechanism
       [ ] One improvement, with Attack Run — After
       [ ] What's Still Broken, including the production trade
       [ ] At least four new commits
       [ ] The SAME repository URL as last unit

     Do not delete and recreate this repository.
     ═════════════════════════════════════════════════════════════════════ -->

---

📖 **How to run this project: [RUNNING.md](RUNNING.md)**
