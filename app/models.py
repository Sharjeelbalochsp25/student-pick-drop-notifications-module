from datetime import datetime
from app.database import db


class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)

    student_name = db.Column(db.String(100), nullable=False)

    parent_phone = db.Column(db.String(20), nullable=False)

    vehicle_number = db.Column(db.String(20), nullable=False)

    route = db.Column(db.String(100), nullable=False)

    status = db.Column(
        db.String(30),
        nullable=False,
        default="Vehicle Near Pickup"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )