from flask import Flask, jsonify
from models import db, Student # import db and model from models.py
#Initialize flask
app=flask(__name__)

#configure the database
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///instance/students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=FALSE

#initialize sqlalchemy

db=SQLAlchemy(app)

#import models after db is defined

from models import students
#create database tables

with app.app_context():
    db.create_all()
#routin

@app.route('/')

def home():
    return{"message":"Wlecome to the students API!"}

if __name__=='__main__':
    app.run(debug=True,port=5555)