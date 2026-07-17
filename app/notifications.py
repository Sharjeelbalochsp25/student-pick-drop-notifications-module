from flask import request, jsonify
from .database import db
from .models import Notification


# Create Notification
def create_notification():
    data = request.get_json()

    notification = Notification(
        student_name=data["student_name"],
        parent_phone=data["parent_phone"],
        vehicle_number=data["vehicle_number"],
        route=data["route"],
        status=data.get("status", "Vehicle Near Pickup")
    )

    db.session.add(notification)
    db.session.commit()

    return jsonify({
        "message": "Notification created successfully",
        "data": {
            "id": notification.id,
            "student_name": notification.student_name,
            "parent_phone": notification.parent_phone,
            "vehicle_number": notification.vehicle_number,
            "route": notification.route,
            "status": notification.status
        }
    }), 201


# Get All Notifications
def get_notifications():
    notifications = Notification.query.all()

    result = []

    for notification in notifications:
        result.append({
            "id": notification.id,
            "student_name": notification.student_name,
            "parent_phone": notification.parent_phone,
            "vehicle_number": notification.vehicle_number,
            "route": notification.route,
            "status": notification.status,
            "created_at": notification.created_at
        })

    return jsonify(result)


# Get Notification by ID
def get_notification(id):
    notification = Notification.query.get_or_404(id)

    return jsonify({
        "id": notification.id,
        "student_name": notification.student_name,
        "parent_phone": notification.parent_phone,
        "vehicle_number": notification.vehicle_number,
        "route": notification.route,
        "status": notification.status,
        "created_at": notification.created_at
    })


# Update Notification
def update_notification(id):
    notification = Notification.query.get_or_404(id)

    data = request.get_json()

    notification.status = data["status"]

    db.session.commit()

    return jsonify({
        "message": "Notification updated successfully"
    })


# Delete Notification
def delete_notification(id):
    notification = Notification.query.get_or_404(id)

    db.session.delete(notification)
    db.session.commit()

    return jsonify({
        "message": "Notification deleted successfully"
    })