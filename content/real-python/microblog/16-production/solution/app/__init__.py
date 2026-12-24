from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

load_dotenv()  # before config, which reads the settings

from app.log import start_log  # noqa: E402
from config import Config  # noqa: E402

# Made without an app. create_app() connects them to the one it makes.
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = "auth.login"  # where login_required sends people


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    if not app.config["SECRET_KEY"]:
        # Better no app than one whose sessions anybody can forge.
        raise RuntimeError("Set SECRET_KEY: in production there is no second value for it.")

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    start_log(app)

    # Imported here and not at the start: these files import db from this one.
    from app.api import bp as api_bp
    from app.auth import bp as auth_bp
    from app.errors import bp as errors_bp
    from app.exports import bp as exports_bp
    from app.health import bp as health_bp
    from app.main import bp as main_bp
    from app.messages import bp as messages_bp

    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(auth_bp)
    app.register_blueprint(errors_bp)
    app.register_blueprint(exports_bp)
    app.register_blueprint(health_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(messages_bp)
    return app
