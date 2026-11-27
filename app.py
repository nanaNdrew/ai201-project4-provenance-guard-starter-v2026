#!/usr/bin/env python3
"""
Provenance Guard — the web service.

    python app.py

Then, in another terminal:

    curl -X POST http://127.0.0.1:5000/ping \
      -H "Content-Type: application/json" \
      -d '{"message": "hello"}'

That's the example route. It works right now, before you've written anything.
**Leave it alone** — it's your control. When something breaks later, check that
`/ping` still answers: if it does, the problem is in your handler; if it
doesn't, it's the service itself.

Routes:

    POST /ping        the worked example. Already works. Don't edit it
    POST /submit      ← YOU BUILD THIS (Milestone 3, 4, 5)
    POST /appeal      ← YOU BUILD THIS (Milestone 5)
    GET  /log         the audit log. Already works
    GET  /health      is the service up, is the model loaded, and process stats
    GET  /metrics     live session telemetry, latencies, and audit summary
"""

import os
import resource
import statistics
import sys
import threading
import time
import uuid

from flask import Flask, g, jsonify, request
from werkzeug.exceptions import HTTPException

import audit
import config
import detector
import scoring
import stylometry

app = Flask(__name__)

_START_TIME = time.monotonic()
_METRICS_LOCK = threading.Lock()
_metrics = {
    "requests_total": 0,
    "status_counts": {},
    "route_counts": {},
    "cold_submit_ms": None,
    "model_load_ms": None,
    "warm_submit_ms": [],
    "model_ms": [],
    "style_ms": [],
}


def _server_mode() -> str:
    """Identify whether the app is running under gunicorn or Flask dev."""
    return "gunicorn" if "gunicorn" in sys.modules else "flask-dev"


def _process_rss_mb() -> float:
    """Return peak resident set size in MiB without spawning a subprocess."""
    usage = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    divisor = (1024 * 1024) if sys.platform == "darwin" else 1024
    return round(usage / divisor, 2)


def _uptime_seconds() -> float:
    return round(time.monotonic() - _START_TIME, 2)


def _percentile(values: list[float], pct: float) -> float | None:
    """Compute a sorted percentile from a list of millisecond timings."""
    if not values:
        return None
    ordered = sorted(values)
    idx = min(max(int(round((pct / 100.0) * (len(ordered) - 1))), 0), len(ordered) - 1)
    return round(ordered[idx], 2)


def _summarize_request_input() -> dict:
    """Build a bounded, structured input summary for request telemetry."""
    if request.method == "GET":
        return {"query": dict(request.args)} if request.args else {}
    payload = request.get_json(silent=True)
    if isinstance(payload, dict):
        summary = {}
        if "creator_id" in payload:
            cid = payload.get("creator_id")
            summary["creator_id"] = cid if isinstance(cid, str) else type(cid).__name__
        if "text" in payload:
            txt = payload.get("text")
            if isinstance(txt, str):
                summary["text_chars"] = len(txt)
                summary["text_preview"] = txt[:60]
            else:
                summary["text_type"] = type(txt).__name__
        if "content_id" in payload:
            summary["content_id"] = payload.get("content_id")
        if "reasoning" in payload and isinstance(payload.get("reasoning"), str):
            summary["reasoning_chars"] = len(payload["reasoning"])
        if "message" in payload:
            summary["message"] = payload.get("message")
        return summary
    return {
        "raw_content_type": request.content_type,
        "content_length": request.content_length,
    }


def _summarize_response_output(response) -> dict:
    """Build a bounded, structured output summary from the JSON response."""
    data = response.get_json(silent=True)
    if not isinstance(data, dict):
        return {"status": response.status_code}
    keys = (
        "ok",
        "content_id",
        "guess",
        "combined_score",
        "confidence",
        "status",
        "error",
        "message",
        "server",
        "rss_mb",
    )
    out = {k: data[k] for k in keys if k in data}
    if not out:
        out["keys"] = sorted(data.keys())[:8]
    return out


@app.before_request
def _start_request_timer():
    """Capture high-resolution wall and CPU start times before routing."""
    g.req_start = time.perf_counter()
    g.cpu_start = time.process_time()
    g.req_meta = {}


@app.after_request
def _record_request_telemetry(response):
    """Attach latency header, update session counters, and log to requests.jsonl."""
    start = getattr(g, "req_start", None)
    cpu_start = getattr(g, "cpu_start", None)
    latency_ms = round((time.perf_counter() - start) * 1000, 2) if start is not None else 0.0
    cpu_ms = round((time.process_time() - cpu_start) * 1000, 2) if cpu_start is not None else 0.0
    response.headers["X-Response-Time-Ms"] = str(latency_ms)

    route_key = request.path
    status_key = str(response.status_code)
    meta = getattr(g, "req_meta", {}) or {}

    with _METRICS_LOCK:
        _metrics["requests_total"] += 1
        _metrics["status_counts"][status_key] = _metrics["status_counts"].get(status_key, 0) + 1
        _metrics["route_counts"][route_key] = _metrics["route_counts"].get(route_key, 0) + 1
        if meta.get("scored"):
            if meta.get("cold_start"):
                _metrics["cold_submit_ms"] = latency_ms
                if _metrics["model_load_ms"] is None and meta.get("model_ms") is not None:
                    _metrics["model_load_ms"] = meta["model_ms"]
            else:
                _metrics["warm_submit_ms"].append(latency_ms)
            if meta.get("model_ms") is not None:
                _metrics["model_ms"].append(meta["model_ms"])
            if meta.get("style_ms") is not None:
                _metrics["style_ms"].append(meta["style_ms"])

    audit.log_request(
        method=request.method,
        path=route_key,
        status=response.status_code,
        duration_ms=latency_ms,
        cpu_ms=cpu_ms,
        worker_pid=os.getpid(),
        input_data=_summarize_request_input(),
        output_data=_summarize_response_output(response),
        remote_addr=request.remote_addr,
        content_length=request.content_length,
        server=_server_mode(),
        **meta,
    )
    return response


@app.errorhandler(Exception)
def _handle_unexpected_error(exc):
    """Ensure unhandled exceptions leave a structured error record and return JSON."""
    if isinstance(exc, HTTPException):
        return exc
    payload = request.get_json(silent=True)
    creator_id = payload.get("creator_id", "unknown") if isinstance(payload, dict) else "unknown"
    audit.log_rejection(
        creator_id=creator_id if isinstance(creator_id, str) else "unknown",
        reason="internal_error",
        detail=f"{type(exc).__name__}: {exc}",
        path=request.path,
    )
    return jsonify({
        "error": "internal_error",
        "message": "An unexpected internal error occurred.",
    }), 500


if config.PRELOAD_MODEL:
    _preload_start = time.perf_counter()
    detector.warm_up()
    _metrics["model_load_ms"] = round((time.perf_counter() - _preload_start) * 1000, 2)


# ── Rate limiting — UNIT 8 ────────────────────────────────────────────────────
# Off until you turn it on. In unit 8, Milestone 1:
#
#   1. Set RATE_LIMITING_ENABLED = True in config.py (or AI201_RATE_LIMITS=1)
#   2. Choose your numbers there
#   3. Uncomment the @limiter.limit(...) line on /submit below
#
# The order doesn't matter. While limiting is off, that decorator is a no-op
# that quietly does nothing, so uncommenting it early costs you nothing — but
# it also means no 429 until you've done step 1.
#
# The storage backend is preconfigured, which stops Flask-Limiter printing a
# warning on every start. In-memory is right for one laptop and wrong for
# anything real — a restart forgets every count.

class _LimiterOff:
    """
    Stands in for the real limiter while rate limiting is off.

    It makes @limiter.limit(...) a decorator that returns the route
    untouched, so uncommenting the line before you flip the setting is
    harmless instead of a crash on startup.
    """

    def limit(self, *args, **kwargs):
        return lambda view: view


limiter = _LimiterOff()
if config.RATE_LIMITING_ENABLED:
    from flask_limiter import Limiter
    from flask_limiter.util import get_remote_address

    def rate_limit_key():
        """
        Who a request counts against.

        Falling back to the caller's address is the easy version. Unit 8's
        stretch asks about per-creator limits instead — and the difference
        matters: one script can look like a thousand callers, and one household
        can look like one.
        """
        payload = request.get_json(silent=True)
        # A body that parses as JSON but isn't an object — a bare list or
        # string — has no .get. Without this guard the key function raises
        # BEFORE the route runs, and a malformed request becomes a 500 that
        # looks like your handler crashed when your handler never ran.
        if not isinstance(payload, dict):
            return get_remote_address()
        creator = payload.get("creator_id")
        return creator if isinstance(creator, str) and creator.strip() else get_remote_address()

    limiter = Limiter(
        key_func=rate_limit_key,
        app=app,
        storage_uri=config.RATE_LIMIT_STORAGE,
        default_limits=[],
    )

    @app.errorhandler(429)
    def rate_limited(exc):
        """
        A rejected request still leaves a trace.

        ⚠️ An attack that shows up only as an absence is one you'll never find.
        """
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            payload = {}
        audit.log_rejection(
            creator_id=payload.get("creator_id", "unknown"),
            reason="rate_limited",
            limit=str(exc.description),
        )
        return jsonify({
            "error": "rate_limited",
            "message": "Too many submissions. Try again shortly.",
            "limit": str(exc.description),
        }), 429


# ── The worked example. Already works. Don't edit. ────────────────────────────

@app.post("/ping")
def ping():
    """
    Everything a route needs, in six lines.

    JSON arrives as a dict. You pull things out of it. You return a dict and
    the framework turns it into a response. That's the whole idea.
    """
    payload = request.get_json(silent=True) or {}
    return jsonify({
        "ok": True,
        "you_sent": payload.get("message"),
        "service": "provenance-guard",
    })


@app.get("/health")
def health():
    """Is the service up, has the model loaded, and what is the process footprint?"""
    loaded = detector._model is not None
    with _METRICS_LOCK:
        model_load_ms = _metrics["model_load_ms"]
        requests_total = _metrics["requests_total"]
    return jsonify({
        "ok": True,
        "server": _server_mode(),
        "pid": os.getpid(),
        "uptime_seconds": _uptime_seconds(),
        "rss_mb": _process_rss_mb(),
        "detector_model": config.DETECTOR_MODEL,
        "detector_loaded": loaded,
        "model_load_ms": model_load_ms,
        "rate_limiting": config.RATE_LIMITING_ENABLED,
        "requests_total": requests_total,
        "log_entries": len(audit.read_entries()),
        "request_log_entries": len(audit.read_request_entries()),
    })


@app.get("/metrics")
def metrics():
    """Operational metrics: request counts, warm/cold submit latencies, and audit totals."""
    with _METRICS_LOCK:
        warm = list(_metrics["warm_submit_ms"])
        cold_submit_ms = _metrics["cold_submit_ms"]
        model_load_ms = _metrics["model_load_ms"]
        model_ms = list(_metrics["model_ms"])
        style_ms = list(_metrics["style_ms"])
        requests_total = _metrics["requests_total"]
        status_counts = dict(_metrics["status_counts"])
        route_counts = dict(_metrics["route_counts"])

    audit_entries = audit.read_entries()
    decisions_by_guess = {"human": 0, "unsure": 0, "ai": 0}
    appeals_total = 0
    rejections_by_reason: dict[str, int] = {}

    for entry in audit_entries:
        event = entry.get("event")
        if event == "appeal":
            appeals_total += 1
        elif event == "rejected":
            reason = entry.get("reason") or "unknown"
            rejections_by_reason[reason] = rejections_by_reason.get(reason, 0) + 1
        elif entry.get("guess") in decisions_by_guess:
            decisions_by_guess[entry["guess"]] += 1

    warm_stats = {
        "count": len(warm),
        "min_ms": round(min(warm), 2) if warm else None,
        "mean_ms": round(statistics.mean(warm), 2) if warm else None,
        "p50_ms": _percentile(warm, 50),
        "p95_ms": _percentile(warm, 95),
        "max_ms": round(max(warm), 2) if warm else None,
    }

    return jsonify({
        "server": _server_mode(),
        "pid": os.getpid(),
        "uptime_seconds": _uptime_seconds(),
        "rss_mb": _process_rss_mb(),
        "detector_model": config.DETECTOR_MODEL,
        "detector_loaded": detector._model is not None,
        "model_load_ms": model_load_ms,
        "rate_limiting": config.RATE_LIMITING_ENABLED,
        "session": {
            "requests_total": requests_total,
            "status_counts": status_counts,
            "route_counts": route_counts,
            "submit_latency_ms": {
                "cold_count": 1 if cold_submit_ms is not None else 0,
                "cold_ms": cold_submit_ms,
                "warm": warm_stats,
                "mean_model_ms": round(statistics.mean(model_ms), 2) if model_ms else None,
                "mean_style_ms": round(statistics.mean(style_ms), 2) if style_ms else None,
            },
        },
        "audit_summary": {
            "total_entries": len(audit_entries),
            "decisions_total": sum(decisions_by_guess.values()),
            "decisions_by_guess": decisions_by_guess,
            "appeals_total": appeals_total,
            "rejections_total": sum(rejections_by_reason.values()),
            "rejections_by_reason": rejections_by_reason,
        },
    })


# ── YOU BUILD THIS ────────────────────────────────────────────────────────────

@app.post("/submit")
@limiter.limit(f"{config.RATE_LIMIT_PER_MINUTE}/minute;{config.RATE_LIMIT_PER_DAY}/day")
def submit():
    """
    Take a piece of text, decide about it, log the decision, answer.
    """
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        audit.log_rejection(creator_id="unknown", reason="malformed_json")
        return jsonify({"error": "bad_request", "message": "Expected a JSON object."}), 400

    creator_id = payload.get("creator_id")
    if not creator_id or not isinstance(creator_id, str) or not creator_id.strip():
        creator_id = "anonymous"

    text = payload.get("text")
    if text is None or not isinstance(text, str) or not text.strip():
        audit.log_rejection(creator_id=creator_id, reason="missing_or_empty_text")
        return jsonify({"error": "bad_request", "message": "Field 'text' must be a non-empty string."}), 400

    if len(text) > 50000:
        audit.log_rejection(creator_id=creator_id, reason="payload_too_large", detail=f"Length {len(text)} exceeds limit of 50000")
        return jsonify({"error": "payload_too_large", "message": "Payload exceeds maximum allowed text length of 50,000 characters."}), 413

    was_loaded = detector._model is not None
    t_model_start = time.perf_counter()
    try:
        model_score = detector.model_signal(text)
    except ValueError as exc:
        audit.log_rejection(creator_id=creator_id, reason="text_too_short", detail=str(exc))
        return jsonify({"error": "bad_request", "message": str(exc)}), 400
    except detector.DetectorUnavailable as exc:
        audit.log_rejection(creator_id=creator_id, reason="detector_unavailable", detail=str(exc))
        return jsonify({"error": "service_unavailable", "message": str(exc)}), 503
    model_ms = round((time.perf_counter() - t_model_start) * 1000, 2)
    cold_start = (not was_loaded) and (detector._model is not None)

    content_id = str(uuid.uuid4())
    t_style_start = time.perf_counter()
    style_score = stylometry.style_signal(text)
    style_ms = round((time.perf_counter() - t_style_start) * 1000, 2)
    combined_score = scoring.combine_signals(model_score, style_score)

    guess, label = scoring.score_to_label(combined_score)
    confidence = round(abs(combined_score - 0.5) * 2, 2)
    latency_ms = round((time.perf_counter() - g.req_start) * 1000, 2)

    g.req_meta.update({
        "scored": True,
        "cold_start": cold_start,
        "model_ms": model_ms,
        "style_ms": style_ms,
        "input_chars": len(text),
        "guess": guess,
    })

    audit.log_decision(
        content_id=content_id,
        creator_id=creator_id,
        guess=guess,
        model_score=model_score,
        style_score=style_score,
        combined_score=combined_score,
        label=label,
        status="decided",
        latency_ms=latency_ms,
        model_ms=model_ms,
        style_ms=style_ms,
        cold_start=cold_start,
        input_chars=len(text),
    )

    return jsonify({
        "content_id": content_id,
        "guess": guess,
        "confidence": confidence,
        "label": label,
        "model_score": model_score,
        "style_score": style_score,
        "combined_score": combined_score,
        "latency_ms": latency_ms,
        "model_ms": model_ms,
        "style_ms": style_ms,
        "cold_start": cold_start,
    }), 200


@app.post("/appeal")
def appeal():
    """
    A writer says you got it wrong.

    Expects JSON:
        {"content_id": "...", "reasoning": "..."}

    1. Checks content_id exists in audit log.
    2. Logs appeal with audit.log_appeal, moving status to under_review.
    3. Confirms to the writer.
    """
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        audit.log_rejection(creator_id="unknown", reason="appeal_malformed_json")
        return jsonify({"error": "bad_request", "message": "Expected a JSON object."}), 400

    content_id = payload.get("content_id")
    if not content_id or not isinstance(content_id, str) or not content_id.strip():
        audit.log_rejection(creator_id="unknown", reason="appeal_missing_content_id")
        return jsonify({"error": "bad_request", "message": "Field 'content_id' is required."}), 400

    reasoning = payload.get("reasoning")
    if not reasoning or not isinstance(reasoning, str) or not reasoning.strip():
        audit.log_rejection(creator_id="unknown", reason="appeal_missing_reasoning", content_id=content_id)
        return jsonify({"error": "bad_request", "message": "Field 'reasoning' is required."}), 400

    existing_entries = audit.entries_for(content_id.strip())
    if not existing_entries:
        audit.log_rejection(creator_id="unknown", reason="appeal_content_not_found", content_id=content_id)
        return jsonify({
            "error": "not_found",
            "message": f"No submission found for content_id '{content_id}'.",
        }), 404

    creator_id = existing_entries[0].get("creator_id", "unknown")
    audit.log_appeal(
        content_id=content_id.strip(),
        creator_id=creator_id,
        reasoning=reasoning.strip(),
    )

    return jsonify({
        "ok": True,
        "content_id": content_id.strip(),
        "status": "under_review",
        "message": "Appeal recorded successfully. The submission is now under review.",
    }), 200


# ── Already works ─────────────────────────────────────────────────────────────

@app.get("/log")
def get_log():
    """
    The audit log, most recent last.

        curl "http://127.0.0.1:5000/log?limit=10"

    You need this in unit 8 to paste entries into your README, and you need it
    now to see whether your logging is actually working.
    """
    limit = request.args.get("limit", type=int)
    entries = audit.read_entries(limit=limit)
    return jsonify({"count": len(entries), "entries": entries})


def main():
    print(f"Provenance Guard on http://{config.HOST}:{config.PORT}")
    print(f"  detector model:  {config.DETECTOR_MODEL}")
    print(f"  rate limiting:   {'ON' if config.RATE_LIMITING_ENABLED else 'off (unit 8)'}")
    print(f"  audit log:       {config.AUDIT_LOG}")
    print()
    print("Check it's alive:")
    print(f'  curl -X POST http://{config.HOST}:{config.PORT}/ping \\')
    print('    -H "Content-Type: application/json" \\')
    print("    -d '{\"message\": \"hello\"}'")
    print()
    # debug=True hands out an interactive debugger, so it's local-only — see config.py
    app.run(host=config.HOST, port=config.PORT, debug=config.DEBUG)


if __name__ == "__main__":
    main()
