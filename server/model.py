from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy() #create db instance 

class Student(db.model):
    __tablename__='Students'
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100))
    age=db.Column(db.Integer)
    course=db.Column(db.String(100))

def__repr__(self):
    return f"<Student{self.name}>"