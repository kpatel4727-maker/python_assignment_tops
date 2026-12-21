"""Utilities for comparing fictional mobile recharge plans."""

def price_per_gb(price_inr, data_gb):
    """Return the price in INR per GB."""
    if data_gb <= 0:
        raise ValueError("data_gb must be greater than zero")
    return price_inr / data_gb


def validity_label(days):
    """Classify a recharge validity by its approximate duration."""
    if 28 <= days <= 31:
        return "Monthly"
    if 84 <= days <= 90:
        return "Quarterly"
    return "Other"
