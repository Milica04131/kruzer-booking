import os
from flask import Flask
from database import db

app = Flask(__name__)

# lokacija baze
os.makedirs(app.instance_path, exist_ok = True)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///krstarenje.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

import models

# kreiranje tabela
with app.app_context():
    db.create_all()

    print("Baza je kreirana")
    print("Tabele su kreirane")