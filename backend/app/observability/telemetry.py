from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from threading import Lock


@dataclass(frozen=True)
class RequestMetric:
    method: str
    route: str
    status_code: int
    duration_ms: float


class RequestTelemetry:
    """Bounded, in-memory HTTP telemetry that never stores request content."""

    def __init__(self, capacity: int = 500) -> None:
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._metrics: deque[RequestMetric] = deque(maxlen=capacity)
        self._lock = Lock()

    def record(
        self, *, method: str, route: str, status_code: int, duration_ms: float
    ) -> None:
        metric = RequestMetric(
            method=method.upper(),
            route=route,
            status_code=int(status_code),
            duration_ms=max(0.0, float(duration_ms)),
        )
        with self._lock:
            self._metrics.append(metric)

    def summary(self) -> dict[str, object]:
        with self._lock:
            metrics = tuple(self._metrics)

        durations = sorted(metric.duration_ms for metric in metrics)
        count = len(metrics)
        if count:
            p95_index = min(count - 1, max(0, int((count * 0.95) + 0.999) - 1))
            average = sum(durations) / count
            p95 = durations[p95_index]
        else:
            average = 0.0
            p95 = 0.0

        status_counts: dict[str, int] = {}
        route_counts: dict[str, int] = {}
        for metric in metrics:
            status_key = str(metric.status_code)
            status_counts[status_key] = status_counts.get(status_key, 0) + 1
            route_counts[metric.route] = route_counts.get(metric.route, 0) + 1

        return {
            "sample_count": count,
            "average_duration_ms": round(average, 2),
            "p95_duration_ms": round(p95, 2),
            "status_counts": status_counts,
            "route_counts": route_counts,
            "storage": "bounded_in_memory",
            "captures_request_content": False,
        }
