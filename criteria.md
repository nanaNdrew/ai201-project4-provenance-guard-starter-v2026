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

Running on **Path B (local production server via `gunicorn`, with committed logs)** because `torch` + `gpt2` require ~766–851 MiB RAM and exceed a 512 MiB free-tier host.

## 6. Clean-clone `gunicorn` startup and `/health` memory telemetry
Starting `gunicorn -c gunicorn.conf.py app:app` from a fresh checkout using Python 3.13 answers `GET /health` with HTTP `200` in under `2,000 ms`, reporting `server: "gunicorn"`, `rate_limiting: true`, `detector_loaded: false` with `rss_mb` under `100 MiB` before the first `/submit`, and `detector_loaded: true` with `rss_mb` between `600 MiB` and `1,200 MiB` after loading `gpt2`.

**Why this target (and not stricter or looser):**
Verifying both pre-load (`< 100 MiB`) and post-load (`600–1,200 MiB`) RSS proves lazy loading works and empirically demonstrates why Provenance Guard cannot fit on a 512 MiB free host. A stricter `100 ms` boot window is unnecessary over a cold Python process import, while a looser `4,000 MiB` ceiling would fail to catch accidentally spawning multiple `gpt2` copies across `workers > 1`.

---

## 7. Cold vs. warm `/submit` latency and 10-run compute cost SLA
The cold first `POST /submit` completes within `30,000 ms` (`cold_start: true`), and across `10` consecutive warm `POST /submit` requests (`150–300` characters across human, ambiguous, and AI prose), `100%` (10 of 10) complete under `2,500 ms` with an average server compute time under `0.15 s` (`150 ms`).

**Why this target (and not stricter or looser):**
Separating the one-time `~4.7 s` model load from steady-state requests prevents startup I/O from distorting per-request SLAs. A stricter `20 ms` warm limit is unattainable for `gpt2` forward passes on CPU (`~45 ms` measured), whereas a looser `5,000 ms` warm limit would hide a catastrophic regression where `detector._load()` reloads weights on every request.

---

## 8. Full-request structured logging and `/metrics` reconciliation
`100%` of HTTP requests across `/ping`, `/health`, `/submit`, `/appeal`, `/metrics`, `/log`, and rejected calls emit an `X-Response-Time-Ms` header, append a valid JSON record containing `timestamp`, `duration_ms`, `cpu_ms`, `input`, `output`, and `worker_pid` to `logs/requests.jsonl`, and `GET /metrics` reports `session.requests_total` matching the exact count of requests sent prior to `/metrics` in that `gunicorn` session.

**Why this target (and not stricter or looser):**
`100%` logging and header coverage is required because even a small unlogged gap (such as middleware-level `429` rejections) blinds incident debugging and traffic auditing. A looser `90%` threshold would mask broken `after_request` hooks on error paths, while checking exact session counter equality guarantees zero race-condition drift under `gthread`.

---

## 9. Failure-path resilience and structured error logging under `gunicorn`
Across `4` bad-path scenarios — empty `text` (`400`), oversized `>50,000`-char `text` (`413`), a `12`-request single-creator burst tripping rate limiting (`>= 2` HTTP `429` responses), and unavailable model (`DetectorUnavailable` returning `503` JSON) — `100%` (4 of 4) return structured JSON error payloads (`0` unhandled `500` HTML tracebacks) and write corresponding failure records to both `logs/requests.jsonl` and `logs/audit.jsonl`.

**Why this target (and not stricter or looser):**
An unhandled exception or silent `429` leaves no forensic trail and exposes internal tracebacks to callers. Covering all four failure layers (route validation `400`/`413`, `Flask-Limiter` `429`, and model-loader `503`) rather than a single `400` check tests every middleware boundary; relaxing to `< 100%` would permit silent crashes in production.

---

## 10. Zero regression on the original Unit 7/8 evaluation suite under `gunicorn`
Running `run_eval.py` (5 scenarios × 3 trials = `165` HTTP requests) against live `gunicorn -c gunicorn.conf.py app:app` produces `0` HTTP `500` errors, at most `1/10` false positives on Criterion 1 across all 3 trials, `100%` (`15/15`) valid `/appeal` transitions to `under_review`, and `100%` (`30/30`) `400`/`413` rejections on malformed inputs.

**Why this target (and not stricter or looser):**
Adding `gunicorn`, `after_request` telemetry, and `fcntl.flock` log locking must not alter scoring decisions, thresholds, or route contracts. Requiring `0` regressions on `500`s, appeals, false positives, and input validation directly verifies backward compatibility; demanding Criterion 2 or 3 shifts without changing `scoring.py` would confuse deployment with threshold re-tuning.
