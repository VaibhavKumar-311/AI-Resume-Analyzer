from flask import Flask
from config import Config

from .extensions import db, login_manager


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    login_manager.init_app(app)

    from .auth.routes import auth_bp
    from .resume.routes import resume_bp

    app.register_blueprint(auth_bp)

    app.register_blueprint(resume_bp)

    with app.app_context():
        db.create_all()

    return app