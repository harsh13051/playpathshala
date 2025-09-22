import os

class Config:
    # Secret key for sessions and CSRF protection
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-key")

    # MySQL database connection
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URI",
        "mysql+pymysql://root:harsh7264867686@localhost/gamify_db"
    )

    # Disable modification tracking to save memory
    SQLALCHEMY_TRACK_MODIFICATIONS = False
