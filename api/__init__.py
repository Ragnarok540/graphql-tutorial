from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os

os.putenv('FLASK_APP', 'app.py')

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///sqlite.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)


@app.route('/')
def hello():
    return 'my first API'
