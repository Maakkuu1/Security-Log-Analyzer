
import pandas as pd


def detect_brute_force(logs, threshold=5):

    failed_events = logs[
        logs["event_type"] == "LOGIN_FAILED"
    ]

    attempt_counts = failed_events.groupby(
        "source_ip"
    ).size()

    suspicious_ips = attempt_counts[
        attempt_counts >= threshold
    ]

    results = suspicious_ips.reset_index(
        name="failed_attempts"
    )

    return results
