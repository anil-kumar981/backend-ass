from flask import Flask
from app.routes.customer_api import customer_bp


def create_app():
    app = Flask(__name__)

    # Register blueprints
    app.register_blueprint(customer_bp, url_prefix="/api")

    @app.route("/")
    def index():
        return {"message": "Mock Server is running", "endpoints": ["/api/customers"]}

    return app
