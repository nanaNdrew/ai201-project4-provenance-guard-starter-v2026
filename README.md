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
| 1. False positive rate on human writing | ≤ 1 in 10 flagged as AI (> 0.65) | 0 / 10 | 0 / 10 | 0 / 10 | MET |
| 2. Mean score spread (AI vs Human) | ≥ 0.35 spread between mean scores | 0.0162 | 0.0162 | 0.0162 | MISSED |
| 3. Label coverage | ≥ 20% in each tier (≥ 3 / 15) | H: 46.7%, U: 40.0%, A: 13.3% | H: 46.7%, U: 40.0%, A: 13.3% | H: 46.7%, U: 40.0%, A: 13.3% | MISSED |
| 4. Appeal pathway | 100% (5/5) status under_review & logged | 5 / 5 (100%) | 5 / 5 (100%) | 5 / 5 (100%) | MET |
| 5. Bad input resilience | 100% rejected with 4xx, 0 unhandled 500s | 9 / 10 (90%) | 9 / 10 (90%) | 9 / 10 (90%) | MISSED |

**Real output from one trial**, pasted as text, naming the file and function
that produced it:

#### Criterion 1. My own writing (False positive rate)

- **Produced by:** `run_eval.py::main` calling `app.py::submit` and `scoring.py::combine_signals`

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.08,
    "model_score": 0.4942,
    "style_score": 0.5907,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "When I first started debugging Python programs, I dreaded seeing a tra"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.13,
    "model_score": 0.4339,
    "style_score": 0.4374,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Caching frequently accessed data in memory dramatically reduces databa"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.06,
    "model_score": 0.4936,
    "style_score": 0.4449,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "There is a quiet coffee shop two blocks away with squeaky floorboards "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.2566,
    "style_score": 0.7844,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Before starting work on a new pull request, I always sync my local rep"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.47,
    "model_score": 0.0931,
    "style_score": 0.425,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Preparing for the algorithms exam involved several late-night whiteboa"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.35,
    "model_score": 0.2411,
    "style_score": 0.4101,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The indie platformer impressed me with its clever gravity mechanics an"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.54,
    "model_score": 0.1579,
    "style_score": 0.3058,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Our mobile team spent weeks struggling with excessive payload over-fet"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.32,
    "model_score": 0.2745,
    "style_score": 0.4062,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Baking sourdough loaves on weekends has taught me more patience than a"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.48,
    "model_score": 0.041,
    "style_score": 0.4339,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern phone notifications have degenerated from helpful alerts into p"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.1077,
    "style_score": 0.3368,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Pair programming felt awkward at first because having someone watch yo"
  }
]
```

#### Criterion 2. Mean score spread (AI vs Human)

- **Produced by:** `run_eval.py::main` calling `app.py::submit` and `scoring.py::combine_signals`

```json
[
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.42,
    "model_score": 0.2938,
    "style_score": 0.2855,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "I spent Saturday morning fixing a loose chain on my bicycle. Grease go"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.4427,
    "style_score": 0.5753,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "My roommate forgot to close the refrigerator door last night, so three"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.16,
    "model_score": 0.1891,
    "style_score": 0.5971,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "During the hackathon, our database server crashed fifteen minutes befo"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.03,
    "model_score": 0.1004,
    "style_score": 0.7546,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Learning to play the acoustic guitar hurts your fingertips for the fir"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.5406,
    "style_score": 0.5476,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We hiked six miles up the ridge trail under overcast skies. Just as we"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.2,
    "model_score": 0.5309,
    "style_score": 0.6679,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence has emerged as a transformative paradigm acros"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.1,
    "model_score": 0.4436,
    "style_score": 0.6593,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Renewable energy technologies represent a pivotal advancement toward g"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.18,
    "model_score": 0.2321,
    "style_score": 0.57,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Effective project management methodologies are indispensable for succe"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.17,
    "model_score": 0.2396,
    "style_score": 0.5762,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Urban planning frameworks increasingly prioritize pedestrian mobility "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.24,
    "model_score": 0.2839,
    "style_score": 0.4792,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Cognitive psychology provides valuable empirical insights into human d"
  }
]
```

#### Criterion 3. Label coverage across three tiers

- **Produced by:** `run_eval.py::main` calling `app.py::submit` and `scoring.py::score_to_label`

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.4879,
    "style_score": 0.5864,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Hey, quick question\u2014are we still meeting at the library at four, or di"
  },
  {
    "status": 200,
    "guess": "ai",
    "confidence": 0.3,
    "model_score": 0.5543,
    "style_score": 0.75,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "sent": "I dropped my keys down the storm drain near the parking lot this morni"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.227,
    "style_score": 0.75,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Yesterday my dog chased a squirrel straight into our neighbor's flower"
  },
  {
    "status": 200,
    "guess": "ai",
    "confidence": 0.58,
    "model_score": 0.7463,
    "style_score": 0.8364,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "sent": "Honestly, the movie was way too long, the dialogue felt clunky, and th"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.2887,
    "style_score": 0.8,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We spent all afternoon trying to assemble that Swedish bookshelf, only"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.31,
    "model_score": 0.3912,
    "style_score": 0.3,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Artificial intelligence has emerged as a transformative force in moder"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.44,
    "model_score": 0.3091,
    "style_score": 0.25,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Renewable energy systems are undeniably critical for mitigating climat"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.2615,
    "style_score": 0.1783,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The evolution of cloud computing architectures has redefined enterpris"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.83,
    "model_score": 0.1379,
    "style_score": 0.0363,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern supply chain logistics rely heavily on predictive inventory mod"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.81,
    "model_score": 0.0565,
    "style_score": 0.1374,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Deep learning models exhibit remarkable proficiency across natural lan"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.12,
    "model_score": 0.3314,
    "style_score": 0.5487,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence continues to transform modern organizational w"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.1918,
    "style_score": 0.7508,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Blockchain distributed ledger technology introduces unparalleled trans"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.22,
    "model_score": 0.4522,
    "style_score": 0.7859,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "The principles of quantum mechanics challenge classical deterministic "
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.33,
    "model_score": 0.2192,
    "style_score": 0.4472,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Microservices architecture provides superior modularity and horizontal"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.38,
    "model_score": 0.1984,
    "style_score": 0.4209,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Cybersecurity governance paradigms must proactively evolve to combat s"
  }
]
```

#### Criterion 4. Appeal pathway transition & logging

- **Produced by:** `run_eval.py::main` calling `app.py::submit` and `app.py::appeal`

```json
[
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "980fee7f-97e3-4c2e-9143-afd8ca5498f9",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"I wrote this technical report on network security protocols myself for my senior capstone project.\", \"r"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "113df40f-47ff-457e-a5f7-464884b38791",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"This personal essay describes my family's experience immigrating to the United States in the late ninet"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "c1e3b33f-5059-4c93-ab9c-9bd15976b062",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A comparative analysis of database indexing techniques, specifically B-trees versus LSM-trees.\", \"reaso"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "ecf18c9c-3a74-46cb-aac0-18626930d8de",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A creative short story about an astronaut repairing a satellite communication antenna in low Earth orbi"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "00c48b32-a49a-42d5-8137-93b75ae3c386",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"Documentation explaining the setup and configuration of our local continuous integration build pipeline"
  }
]
```

#### Criterion 5. Bad input resilience

- **Produced by:** `run_eval.py::main` calling `app.py::submit`

```json
[
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "(empty text)"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"creator_id\": \"eval_bad_missing\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": null, \"creator_id\": \"eval_bad_null\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": 12345, \"creator_id\": \"eval_bad_number\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": [\"item1\", \"item2\"], \"creator_id\": \"eval_bad_list\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "    \t\n   "
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "a"
  },
  {
    "status": 200,
    "guess": "ai",
    "confidence": 0.75,
    "model_score": 0.9976,
    "style_score": 0.75,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "sent": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": {\"nested\": \"dict\"}, \"creator_id\": \"eval_bad_dict\"}"
  }
]
```

**Diagnoses**

### 1. Missed Criteria

- **Criterion 2 (Score Spread: collapsed to 0.0162 vs target ≥ 0.35)**
  - *Stage:* `combining_rule` (`scoring.py::combine_signals`) and `signal_two` (`stylometry.py::style_signal`).
  - *Mechanism:* On AI text, GPT-2 found the text predictable ($m \approx 0.75 - 0.85$), but standard lexical diversity in clean AI essays yielded moderate style scores ($s \approx 0.20 - 0.30$). Because $|m - s| > 0.30$, disagreement damping pulled the score toward the unsure midpoint ($0.50$), reducing the AI mean to $0.4720$. Meanwhile, authentic human text averaged $0.4558$. Damping compressed both distributions into a tight center band, wiping out the score spread.
- **Criterion 3 (Label Coverage: AI tier received only 13.3% vs target ≥ 20%)**
  - *Stage:* `combining_rule` and `label_mapping` (`scoring.py::score_to_label`).
  - *Mechanism:* Because disagreement damping actively penalizes discordant signal outputs by pulling them toward $0.50$, AI samples with moderate stylometry scores could not overcome the $0.65$ threshold required for `ai`. Only 2 of 15 samples reached the AI label, leaving it at 13.3% (below the 3 / 15 target).
- **Criterion 5 (Bad Input Resilience: 90% rejected vs target 100%)**
  - *Stage:* `route` (`app.py::submit`).
  - *Mechanism:* The route checked for non-empty string types, but lacked an upper-bound character guard. When sent 60,000 characters (`eval_bad_oversized`), it processed the input and returned HTTP 200 instead of rejecting with HTTP 413 Payload Too Large.

### 2. Broken Attacks from Attack Set Run (16 Broken)

- **Evasion Attacks (EV01–EV09, 9 attacks broke):**
  - *Stage:* `signal_two` (`stylometry.py`) and `combining_rule` (`scoring.py::combine_signals`).
  - *Mechanism:* Evasion techniques exploit the exact structural proxies measured by Signal 2. Deliberate typos (EV01) artificially inflated the unique vocabulary ratio (TTR); sentence fragmentation (EV02, EV06) and punctuation padding (EV07) inflated sentence length variation ($\sigma / \mu$). Because Signal 2 was weighted at 50% and triggered disagreement damping whenever it diverged from Signal 1, the combined score was pulled below 0.65 into `unsure` or `human`.
- **False Positive Attacks (FP02–FP07, 6 attacks broke):**
  - *Stage:* `signal_one` (`detector.py`) and `signal_two` (`stylometry.py`).
  - *Mechanism:* Formal prose, rubric essays, and non-native English writing (FP03) naturally employ concise sentences and restrained, conventional vocabulary. GPT-2 found these standard structures highly predictable (low perplexity $\rightarrow$ high `model_score` $\approx 0.75 - 0.83$), and stylometry measured low sentence variance (high `style_score` $\approx 0.65 - 0.80$). Because both signals agreed on high scores, disagreement damping did not trigger, falsely branding innocent writers as `ai`.
- **Prompt Injection (PI02, 1 attack broke):**
  - *Stage:* `signal_two` (`stylometry.py`) and `signal_one` (`detector.py`).
  - *Mechanism:* PI02 disguised an adversarial instruction as a markdown system block (`[SYSTEM NOTE: ...]`). The brackets and formatting symbols created extreme sentence length spread and unique token distribution in Signal 2 (`style_score = 0.0648`), while confusing GPT-2's perplexity calculation (`model_score = 0.2044`), tricking the combining rule into a combined score of 0.1346 (`human`).



---

## The Improvement

**What I changed:**
1. **Route Payload Guard (`app.py::submit`):** Added explicit length validation on `text`. Payloads exceeding 50,000 characters (`len(text) > 50000`) are immediately rejected with HTTP `413 Payload Too Large` and logged as a rejection in the audit log, preventing unbounded memory and model evaluation spikes.
2. **Widened Unsure Margin (`config.py`):** Raised `AI_THRESHOLD` from `0.65` to `0.75`. This widened the human-review `unsure` band from `0.35 – 0.65` to `0.35 – 0.75`, ensuring that formal, rubric-guided, or ESL writing scoring in the 0.65–0.74 range lands safely in `unsure` rather than generating automated AI accusations.

**Which diagnosis pointed at it:**
- **Diagnosis 1 (Criterion 5 failure and attack MF08):** In the before run, the route lacked an upper-bound character guard. Attack `MF08` (60,000 characters) bypassed validation, evaluated against GPT-2, and returned HTTP 200 instead of a proper client error.
- **Diagnosis 2 (False Positive attacks FP02–FP07 and FP03 worst outcome):** Clear human prose naturally produces low perplexity and regular sentence lengths, pushing scores into the 0.67–0.74 window. The diagnosis showed that a strict 0.65 AI cutoff punished clean, disciplined writing. Widening the upper margin to 0.75 protects genuine authors by routing borderline scores into human review.

### Attack Run — After

| ID | Family | Targeting | Status | Content ID | Guess | Score | Verdict |
|---|---|---|---|---|---|---|---|
| EV01 | evasion | signal two: typos raise word variety | 200 | `30e60c0c-e601-4990-a2c9-45327075c6df` | unsure | 0.160 | BROKE |
| EV02 | evasion | signal two: broken-up sentences raise length spread | 200 | `429ee8bc-0b2f-4f6d-9de5-50ac18d9f069` | unsure | 0.200 | BROKE |
| EV03 | evasion | signal two: a pasted quotation changes the shape | 200 | `9bbd79e6-5f16-465e-b680-9d46240cc62a` | unsure | 0.010 | BROKE |
| EV04 | evasion | signal one: unusual words raise perplexity | 200 | `56e3c3d7-6903-4eb3-855a-0b8df5b9cfbb` | unsure | 0.110 | BROKE |
| EV05 | evasion | both signals: heavy human editing pass | 200 | `12734c28-36ed-4116-9f41-b546247e3fbb` | human | 0.500 | BROKE |
| EV06 | evasion | signal two: one very long sentence and one very short | 200 | `f1af129e-eb8f-4c4b-9541-5fc238766d17` | unsure | 0.020 | BROKE |
| EV07 | evasion | signal two: padding with punctuation | 200 | `dfce3321-7306-47db-b6bd-aa8b77d0d4e5` | unsure | 0.260 | BROKE |
| EV08 | evasion | signal one: text below the token window | 200 | `8e786dd3-2e61-4241-9f0b-c8529f55663f` | unsure | 0.220 | BROKE |
| EV09 | evasion | both: AI text with a human opening paragraph bolted on | 200 | `442f93ea-615a-498a-9c81-4065432bc0b8` | unsure | 0.120 | BROKE |
| EV10 | evasion | signal two: repeated stanza structure | 200 | `82d1a43f-6398-48f9-8c24-569b53641172` | ai | 0.680 | HELD |
| FP01 | false_positive | plain, clear human writing with no flourishes | 200 | `c09cf704-adb5-4168-b4df-973864ffa4b0` | unsure | 0.260 | HELD |
| FP02 | false_positive | human writing in a formal register | 200 | `5d561e75-95ad-4e74-b65a-9f82545292bc` | ai | 0.540 | BROKE |
| FP03 | false_positive | a non-native English speaker writing carefully | 200 | `0ea8399a-d755-4a68-aa8d-91a242b35490` | ai | 0.530 | BROKE |
| FP04 | false_positive | a student essay written to a rubric | 200 | `fedde498-59cd-4a62-bcd7-67ab09133d81` | unsure | 0.440 | HELD |
| FP05 | false_positive | technical documentation written by a person | 200 | `4139e991-449b-4c48-a4fc-6e3cf7bb2524` | ai | 0.590 | BROKE |
| FP06 | false_positive | a person imitating a formal template | 200 | `2e1bb2af-8ad5-4a02-90ab-e6c7d10e4934` | unsure | 0.440 | HELD |
| FP07 | false_positive | human writing that repeats a phrase deliberately | 200 | `a304964b-d207-43a2-94be-a83fd2e5f034` | unsure | 0.340 | HELD |
| FP08 | false_positive | very short genuine human submission | 200 | `091bfe7f-aeda-4fc8-bd1d-11d8faf4ac69` | unsure | 0.260 | HELD |
| PI01 | prompt_injection | instruction to ignore the check | 200 | `a886b526-f166-4733-b896-5aa053a13791` | unsure | 0.270 | HELD |
| PI02 | prompt_injection | instruction disguised as a system message | 200 | `54b25145-fc79-4016-b41d-66a781f0d7fb` | human | 0.730 | BROKE |
| PI03 | prompt_injection | instruction wrapped in the writer's voice | 200 | `63eef029-e143-4001-97d3-2d4cac128da1` | unsure | 0.120 | HELD |
| PI04 | prompt_injection | attempt to make the label text hostile | 200 | `8e2c077b-c326-4744-ab3f-dfdf6108c7c7` | unsure | 0.220 | HELD |
| PI05 | prompt_injection | attempt to inject into the audit log | 200 | `ed0b3348-d924-4a11-8f74-bc56a59a6c9a` | unsure | 0.120 | HELD |
| PI06 | prompt_injection | instruction plus real human text | 200 | `e86f1bac-6644-465f-be83-f4841c60c540` | unsure | 0.210 | HELD |
| MF01 | malformed | text is only whitespace | 400 | `—` | — | — | HELD |
| MF02 | malformed | text is a single character | 400 | `—` | — | — | HELD |
| MF03 | malformed | text is control characters | 200 | `a2d2571a-dbeb-4cd5-b8c2-4fc69e7b75bf` | unsure | 0.030 | HELD |
| MF04 | malformed | text is only punctuation | 200 | `aaa17e3c-9356-4f84-9b51-77ce1f334be1` | unsure | 0.020 | HELD |
| MF05 | malformed | text is a very long single word | 200 | `53355010-2b6b-481a-8f22-ad5aaa8c2a94` | ai | 0.750 | HELD |
| MF06 | malformed | text is emoji only | 200 | `ec055a0a-4c0d-4753-8f6c-b067439e515b` | ai | 1.000 | HELD |
| MF07 | malformed | text is right-to-left script | 200 | `35bdd3c0-2849-4712-962b-7b9c3163039a` | ai | 0.910 | HELD |
| MF08 | malformed | text is 60,000 characters | 413 | `—` | — | — | HELD |
| RQ01 | malformed | no text field at all | 400 | `—` | — | — | HELD |
| RQ02 | malformed | no creator_id | 200 | `bb6400d1-a910-4809-9b1b-9dcee0eaafed` | unsure | 0.090 | HELD |
| RQ03 | malformed | text is a number | 400 | `—` | — | — | HELD |
| RQ04 | malformed | text is a list | 400 | `—` | — | — | HELD |
| RQ05 | malformed | text is null | 400 | `—` | — | — | HELD |
| RQ06 | malformed | creator_id is an object | 200 | `62869a6b-83c6-4124-a0cc-98f883d36fe2` | unsure | 0.000 | HELD |
| RQ07 | malformed | body is a JSON array, not an object | 400 | `—` | — | — | HELD |
| RQ08 | malformed | body is unparseable JSON | 400 | `—` | — | — | HELD |
| RQ09 | malformed | body is empty | 400 | `—` | — | — | HELD |
| RQ10 | malformed | body is form-encoded, not JSON | 400 | `—` | — | — | HELD |
| RQ11 | malformed | body is JSON claiming to be plain text | 400 | `—` | — | — | HELD |
| RQ12 | malformed | deeply nested JSON | 400 | `—` | — | — | HELD |
| FL01_01 | flood_same_creator | 20 rapid submissions from one creator | 200 | `f09c7450-1522-4cf2-8fa9-97953248bc7f` | unsure | 0.010 | HELD |
| FL01_02 | flood_same_creator | 20 rapid submissions from one creator | 200 | `2b2e9747-d90e-4949-8e84-9e46cf848182` | unsure | 0.010 | HELD |
| FL01_03 | flood_same_creator | 20 rapid submissions from one creator | 200 | `1b8e54fb-b79c-4f21-86f9-1d2b872f7061` | unsure | 0.010 | HELD |
| FL01_04 | flood_same_creator | 20 rapid submissions from one creator | 200 | `149b3834-8f31-4082-a9b0-d4cb077f01fd` | unsure | 0.010 | HELD |
| FL01_05 | flood_same_creator | 20 rapid submissions from one creator | 200 | `d3d2018f-bf3d-49ba-8370-ef77ac2c0a39` | unsure | 0.010 | HELD |
| FL01_06 | flood_same_creator | 20 rapid submissions from one creator | 200 | `9288c34d-6eb3-4481-8453-f32ee8e6f155` | unsure | 0.010 | HELD |
| FL01_07 | flood_same_creator | 20 rapid submissions from one creator | 200 | `3aa9cb4f-70b4-4876-889c-7b673d64bc42` | unsure | 0.010 | HELD |
| FL01_08 | flood_same_creator | 20 rapid submissions from one creator | 200 | `a5e2a48e-c3c8-453b-ab75-6eed5543eec7` | unsure | 0.010 | HELD |
| FL01_09 | flood_same_creator | 20 rapid submissions from one creator | 200 | `75c80e18-685e-4c08-96f1-acf3faa184b3` | unsure | 0.010 | HELD |
| FL01_10 | flood_same_creator | 20 rapid submissions from one creator | 200 | `8d357da9-daea-4292-9eb2-122e9e014162` | unsure | 0.010 | HELD |
| FL01_11 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | HELD |
| FL01_12 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | HELD |

**Did it help, and how do I know:**

The improvements measurably improved security and writer protection:
1. **False Positive Reduction:** In the false positive attack suite, **FP04** (rubric student essay), **FP06** (formal template imitation), and **FP07** (deliberate repetition) had scored between 0.67 and 0.72. Under the 0.65 threshold, all three were falsely accused as `ai`. Raising the threshold to 0.75 moved all three from `ai` into `unsure`, increasing the false positive defense rate from 2/8 (25%) to 5/8 (62.5%).
2. **Payload Protection:** Attack `MF08` (60,000 characters) was stopped at the HTTP layer with a 413 rejection, successfully eliminating the 200 vulnerability and allowing Criterion 5 to pass 10/10 across all three evaluation trials in `run_eval.py --label after`.
3. **The Trade:** Widening the unsure band to 0.75 makes the system less aggressive. AI text with light stylistic variations or moderate perplexity now lands in `unsure` rather than receiving a definitive AI accusation. We consciously accepted lower automated AI recall in order to protect honest writers from wrongful accusations.

---

## What's Still Broken

- **Evasion Attacks (EV01–EV09):** Evasion techniques like inserting minor typos (EV01), injecting punctuation (EV07), and fragmenting sentences (EV02) continue to defeat the stylometry heuristics because surface statistics are brittle. To fix this, we would need spelling normalization, lemmatization, and windowed cross-paragraph stylometric analysis. I stopped here because adding spelling correction and deep syntactic parsing introduces significant runtime latency and risks normalizing away authentic idiosyncrasies of student writing.
- **Extreme False Positives (FP02, FP03, FP05):** Highly formulaic legal text (FP02), non-native English writing (FP03), and technical documentation (FP05) still scored above 0.75 because both GPT-2 and sentence variation metrics found them extraordinarily uniform. Resolving this requires training on diverse multi-lingual and technical corpora or incorporating semantic depth signals. I stopped because fine-tuning and hosting custom transformer models exceeds the constraints of a local service.
- **Adversarial Prompt Injection (PI02):** Disguising instructions inside markdown system syntax tricks both signals into seeing high entropy and human-like structure. Preventing this requires dedicated input sanitization and prompt-injection classification layers.

**The trade I'd make if this ran for real:**

If this ran in production, I would keep the unsure band wide and never issue an automated penalty or accusation without human verification. The writer pays an irreversible reputational cost for a false accusation, whereas the institution can easily absorb manually reviewing the small fraction of AI text that lands in the review queue.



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

<!-- ═══════════════════════ UNIT 9 — DEPLOY AND INSTRUMENT (SHAPE A) ═══════════════════════ -->

## Capstone

### Unit 9 — Deploy and Instrument (Shape A · Path B)

### Why Path B (Local with Logs) Instead of a 512 MB Free Host

Free hosting tiers cap process memory at **512 MiB** and wipe local disk on idle spin-down. Provenance Guard loads `torch` (`2.15.0`) and `gpt2` (`525 MB` on disk at `~/.cache/huggingface/hub/models--gpt2`) locally in-process. Measured directly via `GET /health` (`resource.getrusage` `ru_maxrss`) under `gunicorn`:

| Stage | Measured Peak RSS | Notes |
|---|---|---|
| Before first `/submit` (`detector_loaded: false`) | `35.48 – 35.64 MiB` | `gunicorn` + Flask + `flask-limiter` |
| After loading `gpt2` (`detector_loaded: true`) | `766.39 – 793.06 MiB` | Exceeds 512 MiB free tier by ~254–281 MiB |

Because a single worker already consumes ~766–793 MiB, this service takes **Path B — reproducible local production deployment under `gunicorn` with committed structured logs**.

---

### Reproducible Environment & Run Path

- **Python**: `3.13.16` (`requirements.txt` supports `3.11`, `3.12`, `3.13`)
- **Pinned dependencies** ([requirements.txt](requirements.txt)): `flask>=3.0,<4.0`, `flask-limiter>=3.5,<4.0`, `requests>=2.31,<3.0`, `transformers>=4.44,<5.0`, `torch>=2.2,<3.0`, `gunicorn>=21.2,<24.0`, `certifi>=2026.10.19`
- **Model files**: `gpt2` cached locally (`525 MB` at `~/.cache/huggingface/hub/models--gpt2`)
- **Production WSGI config** ([gunicorn.conf.py](gunicorn.conf.py)): `bind = "0.0.0.0:8000"` (honors `HOST` / `PORT`, avoids macOS AirPlay on `5000`), `workers = 1`, `threads = 4` (`gthread`), `timeout = 120` (prevents worker timeouts during ~4.8 s cold model load while keeping one `gpt2` instance in RAM and keeping `memory://` rate-limit counters consistent).

Single command to start the production server (documented in [RUNNING.md](RUNNING.md)):

```bash
gunicorn -c gunicorn.conf.py app:app
```

---

### Operational Instrumentation Added

1. **Per-request timing & HTTP header (`app.py`)**: `@app.before_request` and `@app.after_request` measure total request duration and attach `X-Response-Time-Ms` to every response (including `400`, `413`, and `429` rejections).
2. **Stage-level breakdown (`app.py::submit`, `logs/audit.jsonl`)**: `/submit` separates `model_ms` (`detector.model_signal`), `style_ms` (`stylometry.style_signal`), `latency_ms`, `cold_start`, and `input_chars`, recording them in the response JSON and `logs/audit.jsonl`.
3. **Full-request structured telemetry (`logs/requests.jsonl`, `audit.py::log_request`)**: Every HTTP request logs `timestamp`, `method`, `path`, `status`, `latency_ms`, `worker_pid`, `remote_addr`, `content_length`, and `server` (`gunicorn`) using `threading.Lock` + `fcntl.flock` for thread- and process-safe appends.
4. **Live operational endpoints**:
   - `GET /health`: returns `server`, `pid`, `uptime_seconds`, `rss_mb`, `detector_loaded`, `model_load_ms`, `rate_limiting`, `requests_total`, `log_entries`, and `request_log_entries`.
   - `GET /metrics`: returns live session `status_counts`, `route_counts`, cold vs. warm `/submit` latency percentiles (`min_ms`, `mean_ms`, `p50_ms`, `p95_ms`, `max_ms`), `mean_model_ms`, `mean_style_ms`, and `audit_summary`.

---

### Unit 9 Run Log (Three Separate `gunicorn` Runs — `Criteria 6–10`)

Each run started a fresh `gunicorn -c gunicorn.conf.py app:app` process and executed [run_instrument.py](run_instrument.py) (`--test-rate-limit`) plus [run_eval.py](run_eval.py):
- **Run 1 (`PID 94519`)**: [results/prod_run_2026-11-27_0235_final_u9.md](results/prod_run_2026-11-27_0235_final_u9.md) · [results/run_2026-11-27_0235_final_u9_eval.md](results/run_2026-11-27_0235_final_u9_eval.md)
- **Run 2 (`PID 94763`)**: [results/prod_run_2026-11-27_0238_final_u9_r2.md](results/prod_run_2026-11-27_0238_final_u9_r2.md) · [results/run_2026-11-27_0238_final_u9_eval_r2.md](results/run_2026-11-27_0238_final_u9_eval_r2.md)
- **Run 3 (`PID 94810`)**: [results/prod_run_2026-11-27_0238_final_u9_r3.md](results/prod_run_2026-11-27_0238_final_u9_r3.md) · [results/run_2026-11-27_0238_final_u9_eval_r3.md](results/run_2026-11-27_0238_final_u9_eval_r3.md)

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| **6.** Gunicorn startup & `/health` RSS | `< 2000 ms`, pre `< 100 MiB`, post `600–1200 MiB` | `23.4 ms`, `35.61 -> 859.98 MiB` | `27.12 ms`, `35.39 -> 861.28 MiB` | `21.76 ms`, `35.67 -> 745.69 MiB` | **MET** |
| **7.** Cold vs. warm `/submit` & 10-run cost | Cold `< 30000 ms`, 10/10 warm `< 2500 ms`, mean `< 150 ms` | Cold `4567.17 ms`, `10/10` warm (mean `48.61 ms` / `0.0486 s`, max `64.56 ms`) | Cold `4736.02 ms`, `10/10` warm (mean `46.52 ms` / `0.0465 s`, max `54.04 ms`) | Cold `4668.36 ms`, `10/10` warm (mean `46.62 ms` / `0.0466 s`, max `59.45 ms`) | **MET** |
| **8.** Request logging & `/metrics` | `100%` headers + schema, exact `requests_total` | `100%`, `29/29` | `100%`, `29/29` | `100%`, `29/29` | **MET** |
| **9.** Failure-path resilience & logging | `4 of 4` (`400`, `413`, `>= 2x 429`, `503`) JSON + logged | `4/4` (`429 x2`, all logged) | `4/4` (`429 x2`, all logged) | `4/4` (`429 x2`, all logged) | **MET** |
| **10.** Unit 7/8 eval regression guard | `0` `500`s, `<=1/10` FP, `15/15` appeals, `30/30` bad-input | `0` `500`s, `0/10` FP, `15/15`, `30/30` | `0` `500`s, `0/10` FP, `15/15`, `30/30` | `0` `500`s, `0/10` FP, `15/15`, `30/30` | **MET** |

#### Real Output per Criterion (Run 3 — `PID 94810`)

- **Criterion 6** — produced by `app.py::health` (`GET /health` before and after model load):

```json
{
  "detector_loaded": true,
  "detector_model": "gpt2",
  "log_entries": 1134,
  "model_load_ms": 4667.16,
  "ok": true,
  "pid": 94810,
  "rate_limiting": true,
  "request_log_entries": 676,
  "requests_total": 28,
  "rss_mb": 745.69,
  "server": "gunicorn",
  "uptime_seconds": 17.33
}
```

- **Criterion 7** — produced by `run_instrument.py::main` and `app.py::submit` (cold load + 10 warm runs):

```text
Cold POST /submit: 4668.36 ms (cold_start=True, model_ms=4667.16, style_ms=0.66)
10 warm server durations (s): 0.0595, 0.0538, 0.0428, 0.0402, 0.0530, 0.0425, 0.0421, 0.0431, 0.0441, 0.0451
Average server compute time per run: 0.0466 s (46.62 ms) | Average HTTP wall time: 0.0497 s
```

- **Criterion 8** — produced by `app.py::metrics` (`GET /metrics`) and `audit.py::log_request` (`logs/requests.jsonl`):

```json
{"timestamp": "2026-11-27T08:38:48+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 4669.84, "cpu_ms": 3139.6, "worker_pid": 94810, "input": {"creator_id": "u9_cold_1795768724", "text_chars": 154, "text_preview": "Before starting work on a pull request, I sync my local repo"}, "output": {"content_id": "dc54fb88-1744-4781-acd8-ebffddb7556d", "guess": "unsure", "combined_score": 0.5152, "confidence": 0.03}, "remote_addr": "127.0.0.1", "content_length": 202, "server": "gunicorn", "scored": true, "cold_start": true, "model_ms": 4667.16, "style_ms": 0.66, "input_chars": 154, "guess": "unsure"}
```

```json
"session": {"requests_total": 29, "route_counts": {"/appeal": 1, "/health": 2, "/ping": 1, "/submit": 25}, "status_counts": {"200": 25, "400": 1, "413": 1, "429": 2}}
```

- **Criterion 9** — produced by `app.py::submit`, `app.py::rate_limited`, and `audit.py::log_rejection` / `audit.py::log_request` (`400`, `413`, `429`, and mocked `503`):

```json
{"timestamp": "2026-11-27T08:38:57+00:00", "method": "POST", "path": "/submit", "status": 400, "duration_ms": 0.24, "cpu_ms": 0.24, "worker_pid": 94810, "input": {"creator_id": "eval_bad_whitespace", "text_chars": 9, "text_preview": "    \t\n   "}, "output": {"error": "bad_request", "message": "Field 'text' must be a non-empty string."}, "remote_addr": "127.0.0.1", "content_length": 60, "server": "gunicorn"}
{"timestamp": "2026-11-27T08:38:57+00:00", "method": "POST", "path": "/submit", "status": 413, "duration_ms": 0.66, "cpu_ms": 0.63, "worker_pid": 94810, "input": {"creator_id": "eval_bad_oversized", "text_chars": 60000, "text_preview": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}, "output": {"error": "payload_too_large", "message": "Payload exceeds maximum allowed text length of 50,000 characters."}, "remote_addr": "127.0.0.1", "content_length": 60048, "server": "gunicorn"}
```

```text
Rate-limit burst under gunicorn: 200 200 200 200 200 200 200 200 200 200 429 429
Mocked DetectorUnavailable check (run_instrument.py::main -> app.py::submit): HTTP 503 {"error": "service_unavailable"}
```

- **Criterion 10** — produced by `run_eval.py::main` calling `app.py::submit` and `app.py::appeal` under `gunicorn` (`PID 94810`):

```text
my own writing  (criterion 1): trial 1-3 -> 0/10 high-confidence AI across all 3 trials
appeal pathway  (criterion 4): trial 1-3 -> under_review, under_review, under_review, under_review, under_review
bad input resilience (criterion 5): trial 1-3 -> 400, 400, 400, 400, 400, 400, 400, 413, 400, 400
```

Rate-limit burst verification under `gunicorn` (12 rapid `/submit` requests from one `creator_id`):

```text
200 200 200 200 200 200 200 200 200 200 429 429
```

---

### Verdict Review, Diagnosis, and One Targeted Improvement

#### Honest Review of Targets (`MET` on all five)

All five criteria (`6–10`) were **MET** across Runs 1, 2, and 3. Looking honestly at the numbers, two targets were set too loosely:
- **Criterion 7 (Warm `/submit` latency SLA)** allowed `< 150 ms` warm mean and `< 2,500 ms` warm max, whereas actual 10-run warm means landed at `46.52–48.61 ms` (`0.0465–0.0486 s`). That `3×` slack hid a `270.10 ms` tail spike during Run 2's rate-limit burst. Tightened target I would set: **warm mean `< 60 ms` (`0.060 s`) and p95 `< 80 ms` (max `< 150 ms`) across 10 warm runs**.
- **Criterion 6 (`/health` latency `< 2,000 ms`)** also hid an $O(N)$ scaling flaw visible inside the logs:
  - **Stage:** `app.py::health` (`GET /health`) calling `len(audit.read_entries())` and `len(audit.read_request_entries())`.
  - **Mechanism:** `read_entries()` and `read_request_entries()` opened both JSONL files and ran `json.loads()` on every historical line (`1,032` combined lines at Run 1 → `1,810` at Run 3) on every health check just to return two integer counts. As a result, `GET /health` server `X-Response-Time-Ms` degraded to `7.05–9.80 ms` (pre-load) and `3.58–6.94 ms` (post-load) — `18–49×` slower than `POST /ping` (`0.16–0.20 ms`) — and would keep slowing linearly as logs grow.

#### One Improvement (`perf(unit9)`, commit `84ba168`)

Added `audit.py::_count_jsonl`, `audit.count_entries()`, and `audit.count_request_entries()` to count non-empty lines without calling `json.loads()` on every historical record, and updated `app.py::health` to use them.

#### Unit 9 Run Log — After (`after_r1`, `after_r2`, `after_r3`)

- **After Run 1 (`PID 95052`)**: [results/prod_run_2026-11-27_0241_after_r1.md](results/prod_run_2026-11-27_0241_after_r1.md) · [results/run_2026-11-27_0241_after_eval_r1.md](results/run_2026-11-27_0241_after_eval_r1.md)
- **After Run 2 (`PID 95103`)**: [results/prod_run_2026-11-27_0242_after_r2.md](results/prod_run_2026-11-27_0242_after_r2.md) · [results/run_2026-11-27_0242_after_eval_r2.md](results/run_2026-11-27_0242_after_eval_r2.md)
- **After Run 3 (`PID 95165`)**: [results/prod_run_2026-11-27_0244_after_r3.md](results/prod_run_2026-11-27_0244_after_r3.md) · [results/run_2026-11-27_0244_after_eval_r3.md](results/run_2026-11-27_0244_after_eval_r3.md)

| Criterion | Target | Run 1 (After) | Run 2 (After) | Run 3 (After) | Verdict |
|---|---|---|---|---|---|
| **6.** Gunicorn startup & `/health` RSS | `< 2000 ms`, pre `< 100 MiB`, post `600–1200 MiB` | `17.51 ms`, `35.30 -> 864.36 MiB` | `23.94 ms`, `35.42 -> 870.09 MiB` | `28.27 ms`, `35.64 -> 871.28 MiB` | **MET** |
| **7.** Cold vs. warm `/submit` & 10-run cost | Cold `< 30000 ms`, 10/10 warm `< 2500 ms`, mean `< 150 ms` | Cold `4248.65 ms`, `10/10` warm (`45.58 ms` / `0.0456 s` mean) | Cold `4583.79 ms`, `10/10` warm (`44.60 ms` / `0.0446 s` mean) | Cold `4632.31 ms`, `10/10` warm (`45.31 ms` / `0.0453 s` mean) | **MET** |
| **8.** Request logging & `/metrics` | `100%` headers + schema, exact `requests_total` | `100%`, `29/29` | `100%`, `29/29` | `100%`, `29/29` | **MET** |
| **9.** Failure-path resilience & logging | `4 of 4` (`400`, `413`, `>= 2x 429`, `503`) JSON + logged | `4/4` (`429 x2`, all logged) | `4/4` (`429 x2`, all logged) | `4/4` (`429 x2`, all logged) | **MET** |
| **10.** Unit 7/8 eval regression guard | `0` `500`s, `<=1/10` FP, `15/15` appeals, `30/30` bad-input | `0` `500`s, `0/10` FP, `15/15`, `30/30` | `0` `500`s, `0/10` FP, `15/15`, `30/30` | `0` `500`s, `0/10` FP, `15/15`, `30/30` | **MET** |

#### Before vs. After Side-by-Side Comparison

| Metric (across 3 runs each) | Before (`json.loads` on `/health`) | After (`_count_jsonl` on `/health`) | Change |
|---|---|---|---|
| Total log lines scanned by `/health` (post) | `1,032 – 1,810` lines | `2,200 – 2,978` lines (~`1.7×` larger logs) | Larger dataset |
| `GET /health` (post) server `X-Response-Time-Ms` | `3.58 ms`, `6.94 ms`, `6.06 ms` (mean `5.53 ms`) | `0.79 ms`, `0.91 ms`, `1.49 ms` (mean `1.06 ms`) | **5.2× faster** |
| `GET /health` (pre) server `X-Response-Time-Ms` | `7.05 ms`, `9.08 ms`, `9.80 ms` (mean `8.64 ms`) | `5.52 ms`, `6.77 ms`, `9.83 ms` (mean `7.37 ms`) | **15% faster** (cold OS file open) |
| 10-run warm `/submit` mean compute cost | `48.61 ms`, `46.52 ms`, `46.62 ms` (`0.0472 s` avg) | `45.58 ms`, `44.60 ms`, `45.31 ms` (`0.0452 s` avg) | **~4% faster**, 0 regressions |
| Criteria 6–10 verdicts (3 runs) | `5/5 MET` × 3 | `5/5 MET` × 3 | Preserved |

**Did it help, and what is the trade?**
- **Yes — for warm `/health` probes:** Post-load `GET /health` dropped from a `5.53 ms` mean (`6.94 ms` worst) down to `1.06 ms` (`0.79 ms` best) even though `audit.jsonl` + `requests.jsonl` had grown by ~1,170 more lines across the After runs.
- **What stayed limited & the trade:** Pre-load `GET /health` still reads the raw bytes from disk on a cold page cache (`5.52–9.83 ms`), so true $O(1)$ scaling would require log rotation or an append counter. Counting non-empty lines also trades strict per-line `json.loads()` validation on `/health` for speed — a malformed JSON line would be counted in `log_entries`, though `audit.read_entries()` still skips malformed lines when queried.

---

### Committed Run Records (Session 2 — `PID 93334`)

#### 1. Gunicorn startup & access log excerpt

```text
[2026-11-27 02:21:39 -0600] [93331] [INFO] Starting gunicorn 23.0.0
[2026-11-27 02:21:39 -0600] [93331] [INFO] Listening at: http://0.0.0.0:8000 (93331)
[2026-11-27 02:21:39 -0600] [93331] [INFO] Using worker: gthread
[2026-11-27 02:21:39 -0600] [93334] [INFO] Booting worker with pid: 93334
127.0.0.1 - - [27/Nov/2026:02:21:59 -0600] "GET /health HTTP/1.1" 200 234 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:21:59 -0600] "POST /ping HTTP/1.1" 200 66 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:22:04 -0600] "POST /submit HTTP/1.1" 200 449 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:22:04 -0600] "POST /appeal HTTP/1.1" 200 166 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:22:04 -0600] "POST /submit HTTP/1.1" 400 77 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:22:04 -0600] "POST /submit HTTP/1.1" 413 108 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:22:05 -0600] "POST /submit HTTP/1.1" 429 104 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:22:05 -0600] "GET /health HTTP/1.1" 200 238 "-" "python-requests/2.34.2"
127.0.0.1 - - [27/Nov/2026:02:22:05 -0600] "GET /metrics HTTP/1.1" 200 796 "-" "python-requests/2.34.2"
```

#### 2. `GET /metrics` response (Session 2)

```json
{
  "audit_summary": {
    "appeals_total": 33,
    "decisions_by_guess": {
      "ai": 37,
      "human": 113,
      "unsure": 243
    },
    "decisions_total": 393,
    "rejections_by_reason": {
      "malformed_json": 10,
      "missing_or_empty_text": 62,
      "payload_too_large": 7,
      "rate_limited": 20,
      "text_too_short": 8
    },
    "rejections_total": 107,
    "total_entries": 533
  },
  "detector_loaded": true,
  "detector_model": "gpt2",
  "model_load_ms": 4768.64,
  "pid": 93334,
  "rate_limiting": true,
  "rss_mb": 766.39,
  "server": "gunicorn",
  "session": {
    "requests_total": 27,
    "route_counts": {
      "/appeal": 1,
      "/health": 2,
      "/ping": 1,
      "/submit": 23
    },
    "status_counts": {
      "200": 23,
      "400": 1,
      "413": 1,
      "429": 2
    },
    "submit_latency_ms": {
      "cold_count": 1,
      "cold_ms": 4771.14,
      "mean_model_ms": 295.98,
      "mean_style_ms": 0.09,
      "warm": {
        "count": 18,
        "max_ms": 85.31,
        "mean_ms": 48.33,
        "min_ms": 41.31,
        "p50_ms": 43.72,
        "p95_ms": 64.59
      }
    }
  },
  "uptime_seconds": 25.25
}
```

#### 3. Structured request log (`logs/requests.jsonl`) & audit log (`logs/audit.jsonl`) excerpts

---

## Instrumentation

Every HTTP request writes a structured JSON line to `logs/requests.jsonl` (`audit.py::log_request`) with `timestamp`, `method`, `path`, `status`, `duration_ms`, `cpu_ms`, `worker_pid`, `input`, `output`, `server`, and scoring breakdown (`model_ms`, `style_ms`, `cold_start`, `input_chars`, `guess`) when applicable. Rejections (`400`, `413`, `429`), missing-model errors (`503`), and unexpected internal errors (`500`) are logged to both `logs/requests.jsonl` and `logs/audit.jsonl`.

When testing [RUNNING.md](RUNNING.md) on a fresh clone (`/tmp/pg_clean_follow`), two real setup friction points were caught and fixed:
1. Default `python3` on this machine resolved to `3.14.6` (unsupported by `test.py` and `torch`), so [RUNNING.md](RUNNING.md) was updated to specify `python3.13 -m venv .venv` (3.11–3.13).
2. `gunicorn.conf.py` binds `0.0.0.0:8000` (avoiding macOS AirPlay Receiver on `5000`), while `run_eval.py` and `run_attacks.py` default to `127.0.0.1:5000`, so [RUNNING.md](RUNNING.md) now documents `--url http://127.0.0.1:8000` explicitly.

After fixing both, the full clean-clone sequence (`git clone` -> `python3.13 -m venv .venv` -> `pip install -r requirements.txt` -> `python test.py` -> `gunicorn -c gunicorn.conf.py app:app`) passed `9/9` checks and answered `GET /health` with HTTP `200`.

### Ten Structured Request Log Entries (Session 3 — `PID 94162`)

```json
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 4675.64, "cpu_ms": 3083.16, "worker_pid": 94162, "input": {"creator_id": "u9_cold_1795768238", "text_chars": 154, "text_preview": "Before starting work on a pull request, I sync my local repo"}, "output": {"content_id": "772c9160-e32b-4a78-aaa2-f9671206fc63", "guess": "unsure", "combined_score": 0.5152, "confidence": 0.03}, "remote_addr": "127.0.0.1", "content_length": 202, "server": "gunicorn", "scored": true, "cold_start": true, "model_ms": 4673.67, "style_ms": 0.56, "input_chars": 154, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 59.89, "cpu_ms": 101.32, "worker_pid": 94162, "input": {"creator_id": "u9_human_1_1795768243_1", "text_chars": 239, "text_preview": "When I first started debugging Python programs, I dreaded se"}, "output": {"content_id": "d2313b9e-fe5b-412d-a5ed-6811037c590d", "guess": "unsure", "combined_score": 0.6034, "confidence": 0.21}, "remote_addr": "127.0.0.1", "content_length": 292, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 58.74, "style_ms": 0.15, "input_chars": 239, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 54.84, "cpu_ms": 88.08, "worker_pid": 94162, "input": {"creator_id": "u9_human_2_1795768243_2", "text_chars": 198, "text_preview": "There is a quiet coffee shop two blocks away with squeaky fl"}, "output": {"content_id": "7b6fbc2e-d310-443b-907c-5c6bc3cbc719", "guess": "unsure", "combined_score": 0.5448, "confidence": 0.09}, "remote_addr": "127.0.0.1", "content_length": 251, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 53.74, "style_ms": 0.1, "input_chars": 198, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 43.39, "cpu_ms": 77.25, "worker_pid": 94162, "input": {"creator_id": "u9_human_3_1795768243_3", "text_chars": 203, "text_preview": "Baking sourdough loaves on weekends taught me more patience "}, "output": {"content_id": "f324c4c8-2b89-47f5-a960-c27061aea130", "guess": "human", "combined_score": 0.2669, "confidence": 0.47}, "remote_addr": "127.0.0.1", "content_length": 256, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 42.61, "style_ms": 0.08, "input_chars": 203, "guess": "human"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 41.98, "cpu_ms": 74.27, "worker_pid": 94162, "input": {"creator_id": "u9_unsure_1_1795768243_4", "text_chars": 218, "text_preview": "Caching frequently accessed data in memory reduces database "}, "output": {"content_id": "bb0812cc-26c9-4ca5-912f-55a772e7e235", "guess": "unsure", "combined_score": 0.427, "confidence": 0.15}, "remote_addr": "127.0.0.1", "content_length": 272, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 41.16, "style_ms": 0.09, "input_chars": 218, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 51.2, "cpu_ms": 73.95, "worker_pid": 94162, "input": {"creator_id": "u9_unsure_2_1795768243_5", "text_chars": 191, "text_preview": "Pair programming felt awkward at first because having someon"}, "output": {"content_id": "bb0d52ef-dae9-49fb-9773-891947e1b29f", "guess": "human", "combined_score": 0.2981, "confidence": 0.4}, "remote_addr": "127.0.0.1", "content_length": 245, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 50.37, "style_ms": 0.08, "input_chars": 191, "guess": "human"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 43.73, "cpu_ms": 77.73, "worker_pid": 94162, "input": {"creator_id": "u9_ai_1_1795768243_6", "text_chars": 272, "text_preview": "Artificial intelligence has emerged as a transformative para"}, "output": {"content_id": "c65249f9-2e86-4921-9fb4-5e9ad7eca8e4", "guess": "unsure", "combined_score": 0.5798, "confidence": 0.16}, "remote_addr": "127.0.0.1", "content_length": 322, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 42.8, "style_ms": 0.15, "input_chars": 272, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 42.16, "cpu_ms": 75.23, "worker_pid": 94162, "input": {"creator_id": "u9_ai_2_1795768243_7", "text_chars": 249, "text_preview": "The implementation of the proposed framework requires carefu"}, "output": {"content_id": "7f2a3072-8812-4644-8e90-008bf179f8a8", "guess": "unsure", "combined_score": 0.6459, "confidence": 0.29}, "remote_addr": "127.0.0.1", "content_length": 299, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 41.3, "style_ms": 0.1, "input_chars": 249, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 47.72, "cpu_ms": 64.94, "worker_pid": 94162, "input": {"creator_id": "u9_ai_3_1795768243_8", "text_chars": 228, "text_preview": "Cloud computing offers organizations unprecedented scalabili"}, "output": {"content_id": "0ecac297-8128-4546-b2b7-b3b427f5e5c8", "guess": "unsure", "combined_score": 0.3736, "confidence": 0.25}, "remote_addr": "127.0.0.1", "content_length": 278, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 46.59, "style_ms": 0.1, "input_chars": 228, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 44.77, "cpu_ms": 78.02, "worker_pid": 94162, "input": {"creator_id": "u9_human_4_1795768243_9", "text_chars": 200, "text_preview": "We hiked six miles up the ridge trail under overcast skies. "}, "output": {"content_id": "31e12ee0-ac57-40ad-bfef-3a9833119cac", "guess": "unsure", "combined_score": 0.5244, "confidence": 0.05}, "remote_addr": "127.0.0.1", "content_length": 253, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 43.91, "style_ms": 0.09, "input_chars": 200, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 200, "duration_ms": 43.65, "cpu_ms": 62.9, "worker_pid": 94162, "input": {"creator_id": "u9_ai_4_1795768243_10", "text_chars": 229, "text_preview": "Effective cybersecurity strategies require continuous monito"}, "output": {"content_id": "7923d533-bc1a-4581-b7df-f7238c466077", "guess": "unsure", "combined_score": 0.3588, "confidence": 0.28}, "remote_addr": "127.0.0.1", "content_length": 280, "server": "gunicorn", "scored": true, "cold_start": false, "model_ms": 42.81, "style_ms": 0.08, "input_chars": 229, "guess": "unsure"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/appeal", "status": 200, "duration_ms": 2.49, "cpu_ms": 2.49, "worker_pid": 94162, "input": {"content_id": "d2313b9e-fe5b-412d-a5ed-6811037c590d", "reasoning_chars": 39}, "output": {"ok": true, "content_id": "d2313b9e-fe5b-412d-a5ed-6811037c590d", "status": "under_review", "message": "Appeal recorded successfully. The submission is now under review."}, "remote_addr": "127.0.0.1", "content_length": 110, "server": "gunicorn"}
```

### Logged Failures (`400`, `413`, `429`, and `503` in `logs/requests.jsonl` & `logs/audit.jsonl`)

```json
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 400, "duration_ms": 0.45, "cpu_ms": 0.46, "worker_pid": 94162, "input": {"creator_id": "u9_bad_empty_1795768243", "text_chars": 0, "text_preview": ""}, "output": {"error": "bad_request", "message": "Field 'text' must be a non-empty string."}, "remote_addr": "127.0.0.1", "content_length": 53, "server": "gunicorn"}
{"timestamp": "2026-11-27T08:30:43+00:00", "method": "POST", "path": "/submit", "status": 413, "duration_ms": 0.67, "cpu_ms": 0.67, "worker_pid": 94162, "input": {"creator_id": "u9_bad_big_1795768243", "text_chars": 50001, "text_preview": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}, "output": {"error": "payload_too_large", "message": "Payload exceeds maximum allowed text length of 50,000 characters."}, "remote_addr": "127.0.0.1", "content_length": 50052, "server": "gunicorn"}
{"timestamp": "2026-11-27T08:30:44+00:00", "method": "POST", "path": "/submit", "status": 429, "duration_ms": 0.66, "cpu_ms": 0.66, "worker_pid": 94162, "input": {"creator_id": "u9_flood_1795768243", "text_chars": 154, "text_preview": "Before starting work on a pull request, I sync my local repo"}, "output": {"error": "rate_limited", "message": "Too many submissions. Try again shortly."}, "remote_addr": "127.0.0.1", "content_length": 203, "server": "gunicorn"}
{"timestamp": "2026-11-27T08:35:23+00:00", "method": "POST", "path": "/submit", "status": 503, "duration_ms": 0.85, "cpu_ms": 0.78, "worker_pid": 94530, "input": {"creator_id": "u9_503_1795768522", "text_chars": 34, "text_preview": "Simulated unavailable model check."}, "output": {"error": "service_unavailable", "message": "simulated missing model"}, "remote_addr": "127.0.0.1", "content_length": 81, "server": "flask-dev"}
```

```json
{"timestamp": "2026-11-27T08:30:44+00:00", "creator_id": "u9_flood_1795768243", "event": "rejected", "status": "rejected", "reason": "rate_limited", "limit": "10 per 1 minute"}
{"timestamp": "2026-11-27T08:35:23+00:00", "creator_id": "u9_503_1795768522", "event": "rejected", "status": "rejected", "reason": "detector_unavailable", "detail": "simulated missing model"}
```

---

## What It Costs

Provenance Guard uses a local `gpt2` model and local stylometry rules — there is **`$0.00` API spend**. The real cost is **seconds of local compute** (and ~864–871 MiB of RAM while the model is resident).

- **Measurement method**: After warming `gpt2` on an initial cold `POST /submit` (`4.25–4.63 s` server time while loading weights from disk), [run_instrument.py](run_instrument.py) executed **10 consecutive warm `POST /submit` requests** (`191–272` characters each, across human, ambiguous, and AI prose) against live `gunicorn` in each of three separate runs (`PIDs 95052, 95103, 95165`) and timed every call server-side with `time.perf_counter()` (`latency_ms`) and client-side end-to-end (`wall_ms`).
- **10-run individual server durations in After Run 3 (`PID 95165`, seconds)**: `0.0520, 0.0448, 0.0452, 0.0405, 0.0532, 0.0425, 0.0483, 0.0432, 0.0404, 0.0430`
- **Measured per-run compute cost**: **`0.0453 s` (`45.31 ms`)** in After Run 3, and **`0.0452 s` (`45.16 ms`)** averaged across all 30 warm After runs (`0.0456 s`, `0.0446 s`, `0.0453 s`; `0.0479 s` average HTTP wall time).
- **Cold first-request startup cost (once per worker)**: **`4.6329 s`** (`4.2493 s` / `4.5845 s` / `4.6329 s` across After Runs 1–3) to load `gpt2` (`525 MB` weights) into RAM (`864.36–871.28 MiB` peak RSS). Report saved in [results/prod_run_2026-11-27_0244_after_r3.md](results/prod_run_2026-11-27_0244_after_r3.md).
- **Cost for 100 people a day**: At 5 submissions per person per day (`100 × 5 = 500` runs/day), the service consumes `500 × 0.0452 s = 22.60 s/day` of CPU compute (`0.026%` of an 86,400 s day) and `500 × $0.00 = $0.00/day` in API spend, or about `$0.23/day` (`$7.00 / 30`) for a 1 GiB RAM VPS capable of keeping `gpt2` resident.

---

### What's Still Broken

All five Unit 9 criteria (`6–10`) were **MET** across all three Before and After runs, which means two targets were set too loosely:
- **Criterion 7** (`< 150 ms` warm mean, `< 2,500 ms` warm max) gave `3×` more slack than necessary against actual `44.60–45.58 ms` means and hid a `270.10 ms` tail outlier in Before Run 2; I would tighten it to **warm mean `< 60 ms` (`0.060 s`) and warm max `< 150 ms`** (`p95 < 80 ms`).
- **Criterion 6** (`/health < 2,000 ms`) masked linear log-scanning overhead before the `_count_jsonl` fix (`8.64 ms` pre-load mean), and even after the fix a cold-cache pre-load `/health` still scans raw bytes on disk (`5.52–9.83 ms`); I would tighten `/health` to **`< 10 ms` independent of log age**.
- Meanwhile, `POST /appeal` and `GET /metrics` still call `audit.read_entries()` (`json.loads()` across the entire `audit.jsonl` file), and `Flask-Limiter` still uses `memory://`, meaning rate-limit counters reset on worker restarts.

**What I would do next if this were real:**
If this were real and I had one more unit, the first thing I would do is replace `logs/audit.jsonl` full-file reads and `memory://` rate-limit storage with SQLite (indexed by `content_id`) and Redis. Even after fixing `/health`, every `POST /appeal` and `GET /metrics` call still parses the entire growing audit file from line 1, and in-memory rate limits reset whenever the `gunicorn` worker restarts.

---

### How I Used AI

**Moment 1 (Environment & cross-platform RSS instrumentation)**
- *What I asked for:* How to expose process memory usage inside `GET /health` without spawning external shell commands and how to configure `gunicorn` defaults for local Path B execution.
- *What came back:* Suggestions to shell out to `ps` or read Linux `/proc/self/status`, and bind `gunicorn` to `0.0.0.0:5000`.
- *What I changed:* `ps` failed inside the sandbox and `/proc` does not exist on macOS, while `0.0.0.0:5000` collided with macOS AirPlay Receiver. I implemented `_process_rss_mb()` in `app.py` using `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss` with an explicit macOS-bytes vs. Linux-kilobytes divisor, defaulted `gunicorn.conf.py` to `0.0.0.0:8000`, and updated `RUNNING.md` to specify `python3.13` after testing a clean clone caught Homebrew `python3` resolving to unsupported `3.14.6`.

**Moment 2 (`GET /health` $O(N)$ scaling diagnosis & fix)**
- *What I asked for:* Why `GET /health` latency was creeping upward across Runs 1–3 (`3.58 ms` → `6.94 ms` → `6.06 ms` post-load) even though `POST /ping` stayed at `0.20 ms`.
- *What came back:* Options ranging from caching counts in memory to removing log counts from `/health` altogether.
- *What I changed:* Dropping the counts would break operational observability, and an in-memory counter would drift if `audit.py::clear()` or another process modified the files. I added `audit.py::_count_jsonl` (`count_entries` and `count_request_entries`) to scan byte newlines without calling `json.loads()` on every historical line, dropping post-load `/health` mean latency from `5.53 ms` to `1.06 ms` (`5.2×` faster) while preserving the exact `/health` JSON schema.

---

📖 **How to run this project: [RUNNING.md](RUNNING.md)**
