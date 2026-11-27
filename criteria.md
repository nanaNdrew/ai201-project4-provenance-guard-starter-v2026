# Acceptance criteria — Provenance Guard

Five criteria that say what "working" means for this service, written in unit 7
**before** you built it.

**All five are yours.** None are given.

An acceptance criterion names a number or something plainly observable. *"The
detector is accurate"* is an opinion — and perfect AI detection isn't possible
anyway, so it's an opinion about something nobody can deliver. *"Of 10 pieces I
wrote myself, at most 1 is labelled high-confidence AI"* is a criterion.

Under each, write a sentence or two on **why that target**. *"I allow at most 1
false positive in 10 because on a writing site a wrong accusation costs more
than a missed detection"* is a real answer.

> Missing your own targets next unit costs you nothing. Setting a target so
> easy you can't miss it does.

---

## Pick numbers you can defend

**Cover at least three of these five areas.** They're prompts, not a form.

| Area | A question it could answer |
|---|---|
| False positives | How often may a human's writing get called AI? |
| Score spread | How far apart should clearly-AI and clearly-human text score? |
| Label coverage | Is every one of your three labels actually reachable? |
| The appeal path | Does an appeal always change status and always get recorded? |
| Bad input | What happens when `text` is missing, empty, or enormous? |

Two things worth knowing before you pick numbers:

- **The expensive mistake is one-sided.** Missing some AI text costs the site a
  little. Accusing a real writer costs that person a lot. A criterion that
  treats both errors as equally bad is describing a system nobody would ship.
- **Unit 8 tests across three trials, and the target has to hold across all
  three.** Your first signal runs a model, so identical input can score
  differently twice. A target of "at most 1 in 10" against trials of 2, 1, 2 is
  a **miss**.

---
## 1. False positive rate on human writing is at most 1 in 10

<!-- Your criterion. It must name a number. -->
Across a test set of 10 distinct samples of authentic human writing (including plain prose and conversational explanations), at most 1 of 10 receives a combined score above 0.65 (`high-confidence AI`) across all three evaluation trials.

**Why this target:**
Falsely accusing an innocent author of submitting AI-generated work destroys trust and imposes an unfair burden of proof on the writer, whereas missing an AI submission carries a far lower institutional cost. A strict ceiling of at most 1 false positive in 10 establishes that the service prioritizes protecting authentic writers.

---

## 2. Mean score spread between clearly human and clearly AI text is at least 0.35

<!-- Your criterion. -->
The difference between the mean combined score of 5 clearly AI-generated texts and 5 clearly human-written texts is at least 0.35 (for example, human text averaging ≤ 0.30 and AI text averaging ≥ 0.65).

**Why this target:**
If the two classes of text score within a narrow, compressed band (such as 0.45 to 0.55), the detector lacks meaningful discriminatory power and will collapse into guessing. A spread of at least 0.35 ensures that the combined signals produce strong, distinct separation between authentic and synthetic text.

---

## 3. Label coverage: all three label tiers are reachable and receive at least 20% of decisions on a diverse set

<!-- Your criterion. -->
When evaluated against a balanced test suite of 15 submissions (5 clearly human, 5 ambiguous/hybrid, and 5 clearly AI), every one of the three label tiers (`high-confidence human`, `unsure`, and `high-confidence AI`) is assigned to at least 20% (3 of 15) of the submissions.

**Why this target:**
If any of the three labels is unreachable due to excessive threshold margins or compressed signal outputs, the system degrades into a rigid binary classifier or refuses to acknowledge genuine uncertainty. Demonstrating that all three labels are actively populated validates the threshold boundaries in `config.py`.

---

## 4. Appeal pathway: 100% of valid appeals successfully transition status and persist in the audit log

<!-- Your criterion. -->
100% (5 out of 5) of appeal requests submitted to `POST /appeal` with an existing `content_id` and non-empty `reasoning` return HTTP 200, update the submission's status to `under_review`, and write an immutable event entry to `logs/audit.jsonl` without errors.

**Why this target:**
The appeal mechanism is the only recourse available to a writer who receives an incorrect accusation. If an appeal fails to register, drops the record, or crashes silently, the user experience becomes completely adversarial and unaccountable.

---

## 5. Bad input resilience: 100% of malformed payloads are rejected with 400 or 413, with 0 unhandled 500 crashes

<!-- Your criterion. -->
When sent 10 malformed requests (including missing `text` field, empty string `""`, `null`, non-string payloads, and oversized text exceeding 50,000 characters), the service returns an appropriate 400-level client error (`400 Bad Request` or `413 Payload Too Large`) in 100% of cases, resulting in exactly 0 unhandled `500 Internal Server Error` exceptions.

**Why this target:**
A reliable web service must never crash or leak internal tracebacks on unexpected input. Handlers must validate incoming JSON defensively before passing inputs to downstream tokenizers and models, ensuring predictable service availability.

---

<!-- ─────────────────────────────────────────────────────────────────────────
     UNIT 8 — read this before you change anything above.

     If a criterion turns out to be BROKEN rather than merely unmet, you can
     revise it, and that earns credit. But never delete or edit the original
     line. Add the revision underneath, like this:

         ## 2. Uncertain cases land in the unsure band

         The system handles uncertain cases well.

         **Why this target:** ...

         > **Revised in unit 8:** Text I judged borderline scores between
         > 0.4 and 0.6 in at least 4 of 5 cases.
         >
         > **Why revised:** "well" gave me nothing to check. I couldn't
         > reach a verdict from it at all.

     That's a revision because the criterion couldn't be MEASURED.

     Lowering a target because you missed it is not a revision, and it costs
     you the point:

         ✗ "At most 1 of 10 of my own pieces flagged as AI" → "at most 3
            of 10", because 1 of 10 turned out to be hard.

     A number you missed stays where it is, gets diagnosed, and gets a fix
     attempted. That's where the points are.
     ───────────────────────────────────────────────────────────────────────── -->

---

## Unit 9 — Operational Acceptance Criteria (Shape A: Deploy and instrument)

Running on **Path B (local production server via `gunicorn`, with committed logs)** because `torch` + `gpt2` require ~1 GB+ RAM and exceed a 512 MB free-tier host.

### U9-1. Clean production startup and health telemetry
Starting the service with `gunicorn -c gunicorn.conf.py app:app` boots cleanly, and `GET /health` responds with HTTP 200 in under 2,000 ms reporting `server: "gunicorn"`, `rate_limiting: true`, active `pid`, and current resident memory `rss_mb`.

**Why this target:**
A service that only runs under Flask's single-process development server is not deployable. Verifying that `gunicorn` starts cleanly and exposes process health and memory footprint confirms the run path is reproducible and proves the 512 MB host arithmetic empirically.

---

### U9-2. Warm `/submit` latency SLA vs. cold model load
After the initial `POST /submit` loads `gpt2` into memory (`cold_start: true`, completing within 30,000 ms), 100% of subsequent warm `POST /submit` requests (at least 8 requests across human, ambiguous, and AI inputs) complete in under 2,500 ms each with a mean warm latency under 1,000 ms.

**Why this target:**
Loading `gpt2` from disk on the first request dominates startup latency, whereas steady-state requests run inline in RAM. Measuring and separating cold-start vs. warm latency ensures operational SLAs reflect real steady-state throughput rather than conflating model initialization with per-request cost.

---

### U9-3. Full-request structured logging and live metrics accuracy
100% of HTTP requests across `/ping`, `/health`, `/submit`, `/appeal`, `/metrics`, `/log`, and `400`/`413`/`429` rejections return an `X-Response-Time-Ms` header, append a valid JSON record to `logs/requests.jsonl`, and reconcile with `GET /metrics` (total request count, status distribution, and warm/cold `/submit` latency stats).

**Why this target:**
An audit log alone misses health checks, latency regressions, and traffic volume. Full-request structured logging alongside `/metrics` provides the operational visibility required to monitor performance, verify rate limiting under `gunicorn`, and diagnose bottlenecks without guessing.
