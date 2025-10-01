from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from models import db, Order
from schemas import OrderSchema

order_api = Blueprint("order_api", __name__, url_prefix="/api/orders")

order_schema = OrderSchema()
order_list_schema = OrderSchema(many=True)


@order_api.get("/")
def list_orders():
    return jsonify(order_list_schema.dump(Order.query.all())), 200


@order_api.post("/")
def create_order():
    try:
        order = order_schema.load(request.get_json(), session=db.session)
        db.session.add(order)
        db.session.commit()
        return jsonify(order_schema.dump(order)), 201
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@order_api.get("/client/<int:client_id>")
def list_orders_by_client(client_id):
    orders = Order.query.filter_by(client_id=client_id).all()
    return jsonify(order_list_schema.dump(orders)), 200
