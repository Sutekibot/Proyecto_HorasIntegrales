from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from config import Config
from datetime import timedelta

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()

login_manager.login_view = 'auth.login'
login_manager.login_message = 'Inicia sesion para acceder a esta pagina'

def create_app(config_class = Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.config['SESSION_PERMANENT'] = True
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=10)
    
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    from app import models
    from app.auth import auth as auth_blueprint
    app.register_blueprint(auth_blueprint)
    
    from app.student import estudiante_bp
    app.register_blueprint(estudiante_bp)

    from app.revisor import revisor_bp
    app.register_blueprint(revisor_bp)

    return app