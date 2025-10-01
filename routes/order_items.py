from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from models import db, OrderItem
from schemas import OrderItemSchema

order_item_api = Blueprint("order_item_api", __name__, url_prefix="/api/order_items")

order_item_schema = OrderItemSchema()
order_items_schema = OrderItemSchema(many=True)


@order_item_api.get("/")
def list_order_items():
    order_items = OrderItem.query.all()
    return jsonify(order_items_schema.dump(order_items)), 200


@order_item_api.post("/")
def create_order_item():
    try:
        order_item = order_item_schema.load(request.get_json(), session=db.session)
        db.session.add(order_item)
        db.session.commit()
        return jsonify(order_item_schema.dump(order_item)), 201
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@order_item_api.put("/<int:item_id>")
@order_item_api.patch("/<int:item_id>")
def update_order_item(item_id):
    order_item = OrderItem.query.get_or_404(item_id)
    try:
        updated = order_item_schema.load(
            request.get_json(),
            instance=order_item,
            session=db.session,
            partial=True
        )
        db.session.commit()
        return jsonify(order_item_schema.dump(updated)), 200
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@order_item_api.delete("/<int:item_id>")
def delete_order_item(item_id):
    order_item = OrderItem.query.get_or_404(item_id)
    db.session.delete(order_item)
    db.session.commit()
    return "", 204
