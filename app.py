from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
CORS(app)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["contact_book"]
contacts_collection = db["contacts"]
groups_collection = db["groups"]

# ---------------- CONTACTS ---------------- #

@app.route("/contacts", methods=["GET"])
def get_contacts():
    contacts = []
    for c in contacts_collection.find():
        c["_id"] = str(c["_id"])
        contacts.append(c)
    return jsonify(contacts)

@app.route("/contacts", methods=["POST"])
def add_contact():
    data = request.json
    result = contacts_collection.insert_one(data)
    return jsonify({"id": str(result.inserted_id)})

@app.route("/contacts/<id>", methods=["PUT"])
def update_contact(id):
    data = request.json
    contacts_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": data}
    )
    return jsonify({"message": "Updated"})

@app.route("/contacts/<id>", methods=["DELETE"])
def delete_contact(id):
    contacts_collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Deleted"})

# ---------------- GROUPS ---------------- #

@app.route("/groups", methods=["GET"])
def get_groups():
    groups = []
    for g in groups_collection.find():
        g["_id"] = str(g["_id"])
        groups.append(g)
    return jsonify(groups)

@app.route("/groups", methods=["POST"])
def add_group():
    data = request.json
    result = groups_collection.insert_one(data)
    return jsonify({"id": str(result.inserted_id)})

@app.route("/groups/<id>", methods=["DELETE"])
def delete_group(id):
    groups_collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    app.run(debug=True)