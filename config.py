from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# initialize our app
app = Flask(__name__)
CORS(app)

#specifiy local sqlite database on my machine
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mydatabase.db"
app.config["SQLALCHAMEY_TRACK_MODIFICATIONS"] = False

#creates a db instance that connects to the db we specified above
db = SQLAlchemy(app)
