# Unit 9 Production Run — session1

- Target URL: `http://127.0.0.1:8000`
- Server: `gunicorn` (PID `93252`)
- Timestamp: 2026-11-27T08:21:22+00:00
- Peak RSS before model load: `35.48 MiB` (`detector_loaded=False`)
- Peak RSS after model load: `793.06 MiB` (`detector_loaded=True`)

## Operational Criteria Verdicts

| Criterion | Target | Measured | Verdict |
|---|---|---|---|
| U9-1. Gunicorn startup & /health | `server=gunicorn`, `<2000 ms`, `rate_limiting=true` | `server=gunicorn`, `23.21 ms`, `rss_mb=35.48` | **PASS** |
| U9-2. Cold vs. warm /submit latency | Cold `<30000 ms`, warm max `<2500 ms`, warm mean `<1000 ms` | Cold `4794.81 ms` (`cold_start=True`), warm mean `48.67 ms`, warm max `66.27 ms` | **PASS** |
| U9-3. Full-request logging & /metrics | `100%` `X-Response-Time-Ms`, `/metrics` populated | Headers `100%`, `requests_total=27`, `request_log_entries=26` | **PASS** |

## Per-Request Breakdown

| Step | Status | Wall (ms) | Header `X-Response-Time-Ms` | Model (ms) | Style (ms) | Guess / Note |
|---|---|---|---|---|---|---|
| `GET /health` (pre) | 200 | 23.21 | 4.1 | — | — | `detector_loaded=False` |
| `POST /ping` | 200 | 2.28 | 0.2 | — | — | `ok=True` |
| `POST /submit` (cold) | 200 | 4802.03 | 4796.31 | 4793.42 | 0.82 | `guess=unsure`, `cold_start=True` |
| `POST /submit` (human_1) | 200 | 71.19 | 66.76 | 65.46 | 0.18 | `guess=unsure`, `score=0.6034` |
| `POST /submit` (human_2) | 200 | 56.31 | 52.61 | 51.59 | 0.1 | `guess=unsure`, `score=0.5448` |
| `POST /submit` (human_3) | 200 | 46.2 | 44.2 | 43.25 | 0.1 | `guess=human`, `score=0.2669` |
| `POST /submit` (unsure_1) | 200 | 48.83 | 43.17 | 42.35 | 0.08 | `guess=unsure`, `score=0.427` |
| `POST /submit` (unsure_2) | 200 | 57.22 | 54.76 | 53.93 | 0.1 | `guess=human`, `score=0.2981` |
| `POST /submit` (ai_1) | 200 | 49.09 | 46.92 | 46.03 | 0.13 | `guess=unsure`, `score=0.5798` |
| `POST /submit` (ai_2) | 200 | 44.5 | 42.35 | 41.33 | 0.09 | `guess=unsure`, `score=0.6459` |
| `POST /submit` (ai_3) | 200 | 44.35 | 42.39 | 41.58 | 0.08 | `guess=unsure`, `score=0.3736` |
| `POST /appeal` | 200 | 3.6 | 1.78 | — | — | `status=under_review` |
| `POST /submit` (empty 400) | 400 | 2.34 | 0.57 | — | — | `error=bad_request` |
| `POST /submit` (oversized 413) | 413 | 2.08 | 0.55 | — | — | `error=payload_too_large` |
| `GET /health` (post) | 200 | 3.14 | 1.7 | — | — | `rss_mb=793.06` |

## Rate Limit Burst Under Gunicorn

`200 200 200 200 200 200 200 200 200 200 429 429`

## Live `/health` (post-load)

```json
{
  "detector_loaded": true,
  "detector_model": "gpt2",
  "log_entries": 509,
  "model_load_ms": 4793.42,
  "ok": true,
  "pid": 93252,
  "rate_limiting": true,
  "request_log_entries": 26,
  "requests_total": 26,
  "rss_mb": 793.06,
  "server": "gunicorn",
  "uptime_seconds": 47.12
}
```

## Live `/metrics`

```json
{
  "audit_summary": {
    "appeals_total": 32,
    "decisions_by_guess": {
      "ai": 37,
      "human": 111,
      "unsure": 226
    },
    "decisions_total": 374,
    "rejections_by_reason": {
      "malformed_json": 10,
      "missing_or_empty_text": 61,
      "payload_too_large": 6,
      "rate_limited": 18,
      "text_too_short": 8
    },
    "rejections_total": 103,
    "total_entries": 509
  },
  "detector_loaded": true,
  "detector_model": "gpt2",
  "model_load_ms": 4793.42,
  "pid": 93252,
  "rate_limiting": true,
  "rss_mb": 793.06,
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
      "cold_ms": 4796.31,
      "mean_model_ms": 294.94,
      "mean_style_ms": 0.1,
      "warm": {
        "count": 18,
        "max_ms": 66.76,
        "mean_ms": 45.88,
        "min_ms": 42.31,
        "p50_ms": 43.31,
        "p95_ms": 54.76
      }
    }
  },
  "uptime_seconds": 47.12
}
```
