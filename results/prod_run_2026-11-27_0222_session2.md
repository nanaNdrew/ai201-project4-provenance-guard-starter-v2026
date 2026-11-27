# Unit 9 Production Run — session2

- Target URL: `http://127.0.0.1:8000`
- Server: `gunicorn` (PID `93334`)
- Timestamp: 2026-11-27T08:22:05+00:00
- Peak RSS before model load: `35.64 MiB` (`detector_loaded=False`)
- Peak RSS after model load: `766.39 MiB` (`detector_loaded=True`)

## Operational Criteria Verdicts

| Criterion | Target | Measured | Verdict |
|---|---|---|---|
| U9-1. Gunicorn startup & /health | `server=gunicorn`, `<2000 ms`, `rate_limiting=true` | `server=gunicorn`, `18.56 ms`, `rss_mb=35.64` | **PASS** |
| U9-2. Cold vs. warm /submit latency | Cold `<30000 ms`, warm max `<2500 ms`, warm mean `<1000 ms` | Cold `4769.77 ms` (`cold_start=True`), warm mean `44.44 ms`, warm max `51.48 ms` | **PASS** |
| U9-3. Full-request logging & /metrics | `100%` `X-Response-Time-Ms`, `/metrics` populated | Headers `100%`, `requests_total=27`, `request_log_entries=54` | **PASS** |

## Per-Request Breakdown

| Step | Status | Wall (ms) | Header `X-Response-Time-Ms` | Model (ms) | Style (ms) | Guess / Note |
|---|---|---|---|---|---|---|
| `GET /health` (pre) | 200 | 18.56 | 4.43 | — | — | `detector_loaded=False` |
| `POST /ping` | 200 | 2.5 | 0.23 | — | — | `ok=True` |
| `POST /submit` (cold) | 200 | 4776.6 | 4771.14 | 4768.64 | 0.57 | `guess=unsure`, `cold_start=True` |
| `POST /submit` (human_1) | 200 | 55.8 | 50.89 | 49.55 | 0.17 | `guess=unsure`, `score=0.6034` |
| `POST /submit` (human_2) | 200 | 48.28 | 46.15 | 45.26 | 0.1 | `guess=unsure`, `score=0.5448` |
| `POST /submit` (human_3) | 200 | 44.34 | 42.48 | 41.61 | 0.1 | `guess=human`, `score=0.2669` |
| `POST /submit` (unsure_1) | 200 | 43.35 | 41.32 | 40.48 | 0.09 | `guess=unsure`, `score=0.427` |
| `POST /submit` (unsure_2) | 200 | 53.8 | 51.89 | 51.01 | 0.09 | `guess=human`, `score=0.2981` |
| `POST /submit` (ai_1) | 200 | 43.2 | 41.31 | 40.49 | 0.09 | `guess=unsure`, `score=0.5798` |
| `POST /submit` (ai_2) | 200 | 44.2 | 42.04 | 41.13 | 0.09 | `guess=unsure`, `score=0.6459` |
| `POST /submit` (ai_3) | 200 | 44.86 | 43.01 | 42.1 | 0.08 | `guess=unsure`, `score=0.3736` |
| `POST /appeal` | 200 | 5.28 | 3.4 | — | — | `status=under_review` |
| `POST /submit` (empty 400) | 400 | 2.35 | 0.5 | — | — | `error=bad_request` |
| `POST /submit` (oversized 413) | 413 | 2.15 | 0.54 | — | — | `error=payload_too_large` |
| `GET /health` (post) | 200 | 3.36 | 1.88 | — | — | `rss_mb=766.39` |

## Rate Limit Burst Under Gunicorn

`200 200 200 200 200 200 200 200 200 200 429 429`

## Live `/health` (post-load)

```json
{
  "detector_loaded": true,
  "detector_model": "gpt2",
  "log_entries": 533,
  "model_load_ms": 4768.64,
  "ok": true,
  "pid": 93334,
  "rate_limiting": true,
  "request_log_entries": 54,
  "requests_total": 26,
  "rss_mb": 766.39,
  "server": "gunicorn",
  "uptime_seconds": 25.25
}
```

## Live `/metrics`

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
