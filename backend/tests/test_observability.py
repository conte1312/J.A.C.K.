from __future__ import annotations

import unittest

from app.observability.telemetry import RequestTelemetry


class RequestTelemetryTests(unittest.TestCase):
    def test_summary_is_empty_before_requests(self) -> None:
        telemetry = RequestTelemetry()
        self.assertEqual(telemetry.summary()["sample_count"], 0)

    def test_summary_aggregates_without_request_content(self) -> None:
        telemetry = RequestTelemetry(capacity=3)
        telemetry.record(
            method="get", route="/health", status_code=200, duration_ms=10
        )
        telemetry.record(
            method="post", route="/api/v1/chat", status_code=503, duration_ms=30
        )

        summary = telemetry.summary()
        self.assertEqual(summary["sample_count"], 2)
        self.assertEqual(summary["status_counts"], {"200": 1, "503": 1})
        self.assertEqual(summary["route_counts"], {"/health": 1, "/api/v1/chat": 1})
        self.assertEqual(summary["average_duration_ms"], 20.0)
        self.assertFalse(summary["captures_request_content"])

    def test_capacity_is_bounded(self) -> None:
        telemetry = RequestTelemetry(capacity=2)
        for duration in (1, 2, 3):
            telemetry.record(
                method="GET",
                route="/health",
                status_code=200,
                duration_ms=duration,
            )
        summary = telemetry.summary()
        self.assertEqual(summary["sample_count"], 2)
        self.assertEqual(summary["average_duration_ms"], 2.5)

    def test_capacity_must_be_positive(self) -> None:
        with self.assertRaises(ValueError):
            RequestTelemetry(capacity=0)


if __name__ == "__main__":
    unittest.main()
