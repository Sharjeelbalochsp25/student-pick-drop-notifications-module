import pytest

from app import create_app
from app.database import db


@pytest.fixture
def client():

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    with app.app_context():
        db.create_all()

        yield app.test_client()

        db.session.remove()
        db.drop_all()


def test_create_notification(client):

    response = client.post(
        "/notifications/",
        json={
            "student_name": "Ali",
            "parent_phone": "03001234567",
            "vehicle_number": "BUS-101",
            "route": "North Karachi"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Notification created successfully"


def test_get_notifications(client):

    client.post(
        "/notifications/",
        json={
            "student_name": "Ali",
            "parent_phone": "03001234567",
            "vehicle_number": "BUS-101",
            "route": "North Karachi"
        }
    )

    response = client.get("/notifications/all")

    assert response.status_code == 200

    data = response.get_json()

    assert len(data) == 1