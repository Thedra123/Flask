from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from models import db, Client
from schemas import ClientSchema

client_api = Blueprint("client_api", __name__, url_prefix="/api/clients")

client_schema = ClientSchema()
client_list_schema = ClientSchema(many=True)


@client_api.get("/")
def list_clients():
    return jsonify(client_list_schema.dump(Client.query.all())), 200


@client_api.post("/")
def create_client():
    try:
        client = client_schema.load(request.get_json(), session=db.session)
        db.session.add(client)
        db.session.commit()
        return jsonify(client_schema.dump(client)), 201
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@client_api.get("/<int:client_id>")
def client_by_id(client_id):
    client = Client.query.get_or_404(client_id)
    return jsonify(client_schema.dump(client)), 200


@client_api.put("/<int:client_id>")
@client_api.patch("/<int:client_id>")
def update_client(client_id):
    client = Client.query.get_or_404(client_id)
    try:
        updated = client_schema.load(
            request.get_json(),
            instance=client,
            session=db.session,
            partial=True
        )
        db.session.commit()
        return jsonify(client_schema.dump(updated)), 200
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@client_api.delete("/<int:client_id>")
def delete_client(client_id):
    client = Client.query.get_or_404(client_id)
    db.session.delete(client)
    db.session.commit()
    return "", 204
