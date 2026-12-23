
import os
from dotenv import load_dotenv
from datetime import timedelta
from sqlalchemy.engine import URL

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USERNAME"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")) if os.getenv("DB_PORT") else None,
        database=os.getenv("DB_NAME")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    if not JWT_SECRET_KEY:
        raise RuntimeError("JWT_SECRET_KEY not registered!")
    
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    
    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"