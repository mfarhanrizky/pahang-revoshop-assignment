
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash
from config import Config
from extensions import db, migrate

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate.init_app(app, db)

import models
from models import User




if __name__ == "__main__":
    app.run(debug=True)
