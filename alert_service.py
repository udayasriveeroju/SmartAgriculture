"""Centralized helper for creating dashboard alerts."""
from extensions import db
from models import Alert


def create_alert(user_id, category, message, severity="medium"):
    """Create and persist a new alert. Returns the Alert object."""
    alert = Alert(
        user_id=user_id,
        category=category,
        severity=severity,
        message=message,
    )
    db.session.add(alert)
    db.session.commit()
    return alert
