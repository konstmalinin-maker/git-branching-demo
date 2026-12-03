"""Демонстрация фича-флага: реальные платежи не проводятся."""

import os

FEATURE_PAYMENT_ENABLED = os.getenv("ENABLE_PAYMENT", "false").lower() == "true"


def process_payment(amount):
    if not FEATURE_PAYMENT_ENABLED:
        return "Feature disabled"
    return f"Processing payment of {amount} rubles"
