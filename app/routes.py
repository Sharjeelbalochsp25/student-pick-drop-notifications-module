from flask import Blueprint, jsonify

from .notifications import (
    create_notification,
    get_notifications,
    get_notification,
    update_notification,
    delete_notification
)

notification_bp = Blueprint("notifications", __name__)


@notification_bp.route("/", methods=["GET"])
def home():
    return jsonify({
        "success": True,
        "message": "Notifications API is working!"
    })


@notification_bp.route("/", methods=["POST"])
def create():
    return create_notification()


@notification_bp.route("/all", methods=["GET"])
def get_all():
    return get_notifications()


@notification_bp.route("/<int:id>", methods=["GET"])
def get_one(id):
    return get_notification(id)


@notification_bp.route("/<int:id>", methods=["PUT"])
def update(id):
    return update_notification(id)


@notification_bp.route("/<int:id>", methods=["DELETE"])
def delete(id):
    return delete_notification(id)