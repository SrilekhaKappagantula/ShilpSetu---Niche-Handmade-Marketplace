from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from models import db

from routes.auth import auth_bp
from routes.products import products_bp
from routes.artisans import artisan_bp
from routes.artisan_dashboard import artisan_dashboard_bp
from routes.users import users_bp
from routes.artisan_products import artisan_products_bp
from routes.artisan_stories import artisan_stories_bp
from routes.cart import cart_bp
from routes.orders import orders_bp
from routes.artisan_orders import artisan_orders_bp
from routes.categories import categories_bp
from routes.admin_dashboard import admin_dashboard_bp
from routes.admin_users import admin_users_bp
from routes.admin_orders import admin_orders_bp
from routes.admin_products import admin_products_bp
from routes.admin_categories import admin_categories_bp
from routes.stories import stories_bp
from routes.invoices import invoices_bp
from routes.reviews import reviews_bp
from routes.wishlist import wishlist_bp

import os

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config["SQLALCHEMY_DATABASE_URI"] = \
    f"sqlite:///{os.path.join(BASE_DIR, 'database', 'shilpsetu.db')}"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# JWT CONFIG
app.config["JWT_SECRET_KEY"] = "shilpsetu-secret-key"
app.config["JWT_TOKEN_LOCATION"] = ["headers"]

jwt = JWTManager(app)

CORS(app, resources={r"/api/*": {"origins": "*"}})

db.init_app(app)

app.register_blueprint(
    auth_bp,
    url_prefix="/api/auth"
)

app.register_blueprint(
    products_bp,
    url_prefix="/api/products"
)

app.register_blueprint(
    artisan_bp,
    url_prefix="/api/artisans"
)

app.register_blueprint(
    artisan_dashboard_bp
)
app.register_blueprint(users_bp)
app.register_blueprint(
    artisan_products_bp
)
app.register_blueprint(
    artisan_stories_bp
)
app.register_blueprint(cart_bp)
app.register_blueprint(orders_bp)
app.register_blueprint(artisan_orders_bp)
app.register_blueprint(categories_bp)
app.register_blueprint(
    admin_dashboard_bp
)
app.register_blueprint(admin_users_bp
)
app.register_blueprint(
    admin_orders_bp )
app.register_blueprint(admin_products_bp
)
app.register_blueprint(
    admin_categories_bp)
app.register_blueprint(stories_bp)
app.register_blueprint(invoices_bp)
app.register_blueprint(reviews_bp)
app.register_blueprint(wishlist_bp)

@app.route("/")
def home():
    return {
        "message": "ShilpSetu Backend Running"
    }

if __name__ == "__main__":
    app.run(
        debug=True,
        port=5000
    )