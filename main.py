#make our routes here
#we want a CRUD app, so 4 diff functions

# when we create -- we need everything in out db; this is what we submit for request
#our server is localhost
#an endpoint is wtb comes after the domain (our create endpoint is localhost:5000/create_contact)
#this is a POST request bc we are creating something new (there is GET)
#PATCH request to update our contact, DELETE reqquuest to delete a contact

#our backend will send a response
# response will have a status (200 is success and 404/400 means not found)
#our response/requests will be a json; our api returns the response

from flask import request, jsonify
from config import app, db
from models import Contact

#this is a decorater
#this means we can only use a GET method for our contacts URL
#purpose: gets all the contacts that exist, and converts them to json
@app.route("/contacts", methods=["GET"])
def get_contacts():
    contacts = Contact.query.all()
    json_contacts = list(map(lambda x: x.to_json(), contacts))
    return jsonify({"contacts": json_contacts})

#want to make sure JSON data is valid to create
#.get will give us the json value of a request
@app.route("/create_contact", methods=["POST"])
def create_contact():
    first_name = request.json.get("firstName")
    last_name = request.json.get("lastName")
    email = request.json.get("email")
    phone_number = request.json.get("phoneNumber")

    #make sure above values exist
    if not first_name or not last_name or not email or not phone_number:
        return (
            jsonify({"message": "You must include all values"}),
                       400,
                    )
    
    #if above values exist, make a new contact
    new_contact = Contact(first_name=first_name, last_name=last_name, email=email, phone_number=phone_number)
    
    #add it to db
    try:
        db.session.add(new_contact)     #staging, added, ready to write
        db.session.commmit()            #writes to the db
    except Exception as e:
        return jsonify({"message": str(e)}), 400
    
    return jsonify({"message": "User cerated!"}), 201

#what contact are we updating? what are we updating it with?
#user_id is passed to know which contact to update
@app.route("/update_contact/<int:user_id>", methods=["PATCH"])
def update_contact(user_id):
    #look for contact w/ user_id
    contact = Contact.query.get(user_id)

    if not contact:
        return jsonify({"message": "User not found"}), 404
    
    #if contact user id does exist, do the below:
    #whichever field is updated, updates, otherwise it stays the same
    data = request.json
    contact.first_name = data.get("firstName", contact.first_name) #if you give us a new first name, we update, or we leave it
    contact.last_name = data.get("lastName", contact.last_name)
    contact.email = data.get("email", contact.email)
    contact.phone_numer = data.get("phoneNumber", contact.phone_number)

    db.session.commit()
    return jsonify({"message": "User updated!"}), 200

#takes in id of contact we need to delete
@app.route("/delete_contact/<int:user_id>", methods=["DELETE"])
def delete_contact(user_id):
    contact = Contact.query.get(user_id)

    if not contact:
        return jsonify({"message": "User not found"}), 404
    
    db.session.delete(contact)
    db.session.commit()

    return jsonify({"message": "User deleted!"}), 200



#runs the app
if __name__ == "__main__":

    #creates and spits out a db if it doesn't already exist
    with app.app_context():
        db.create_all()

    #runs our endpoints and api
    app.run(debug=True)


