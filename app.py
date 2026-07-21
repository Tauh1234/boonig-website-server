from flask import Flask
from flask_cors import CORS

from extensions import db
from config import Config

# Import Models
from models.booking import Booking
from models.driver import Driver
from models.car import Car
from models.review import Review


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(app)

    db.init_app(app)

    # -------------------------
    # Import Routes
    # -------------------------

    from routes.booking_routes import booking_bp
    from routes.driver_routes import driver_bp
    from routes.review_routes import review_bp

    # -------------------------
    # Register Blueprints
    # -------------------------

    app.register_blueprint(booking_bp)
    app.register_blueprint(driver_bp)
    app.register_blueprint(review_bp)

    @app.route("/")
    def home():
        return {
            "message": "Faiz Travels Backend Running Successfully 🚖"
        }

    # -------------------------
    # Create Tables
    # -------------------------

    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )