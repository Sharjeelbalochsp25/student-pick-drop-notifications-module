from flask import Flask
from .config import Config
from .database import db


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from .routes import notification_bp
    app.register_blueprint(notification_bp, url_prefix="/notifications")

    with app.app_context():
     from .models import Notification
     db.create_all()

    return app