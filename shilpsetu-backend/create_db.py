import os
from flask import Flask
from models import db, User
import bcrypt

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DATABASE_DIR = os.path.join(
    BASE_DIR,
    "database"
)

os.makedirs(
    DATABASE_DIR,
    exist_ok=True
)

DATABASE_PATH = os.path.join(
    DATABASE_DIR,
    "shilpsetu.db"
)

app.config["SQLALCHEMY_DATABASE_URI"] = \
    f"sqlite:///{DATABASE_PATH}"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():

    db.create_all()

    # Create default admin if not exists
    admin = User.query.filter_by(
        email="admin@shilpsetu.com"
    ).first()

    hashed_password = bcrypt.hashpw(
        "admin123".encode("utf-8"),
        bcrypt.gensalt()
    )

    if not admin:

        admin = User(
            full_name="System Administrator",
            email="admin@shilpsetu.com",
            password_hash=hashed_password.decode(),
            phone="9999999999",
            role="admin",
            is_active=True
        )

        db.session.add(admin)
        db.session.commit()

        print("Default admin created.")

    print("Database Created Successfully")