from datetime import datetime
from flask import current_app


def messaging_suspended():
    """True while email sending and login OTP are paused.

    Pausing ends automatically at MESSAGING_SUSPENDED_UNTIL (UTC, set in config.py),
    so no redeploy is needed on the resume date.
    """
    until = current_app.config.get('MESSAGING_SUSPENDED_UNTIL')
    return bool(until) and datetime.utcnow() < until
