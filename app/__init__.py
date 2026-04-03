from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from config import Config

# Inisialisasi Flask App
db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)

    # load konfigurasi dari Config class
    app.config.from_object(Config)

    # Inisialisasi ekstensi dengan app
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # import model untuk buat tabel di database
    with app.app_context():
        from . import models
        
        # Register Blueprint
        from .routes.auth import auth_bp
        from .routes.member import member_bp
        from .routes.transactions import transaction_bp

        app.register_blueprint(auth_bp, url_prefix='/api/auth')
        app.register_blueprint(member_bp, url_prefix='/api/members')
        app.register_blueprint(transaction_bp, url_prefix='/api/transactions')

    # default route
    @app.route('/')
    def index():
        return "Welcome to the POS API!"
    
    return app