from config import db

#a db model represented as a python class
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80), unique=False, nullable=False)
    last_name = db.Column(db.String(80), unique=False, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20), unique=True, nullable=False)

#json for the api; pass json back and forth so api can communicate
def to_json(self):
    return {
        "id": self.id,
        "firstName": self.first_name,
        "lastName": self.last_name,
        "email": self.email,
        "phoneNumber": self.phone_number,
    }