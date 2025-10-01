from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from models import db, Product
from schemas import ProductSchema

product_api = Blueprint("product_api", __name__, url_prefix="/api/products")

product_schema = ProductSchema()
product_list_schema = ProductSchema(many=True)


@product_api.get("/")
def list_products():
    products = Product.query.all()
    return jsonify(product_list_schema.dump(products)), 200


@product_api.post("/")
def create_product():
    try:
        product = product_schema.load(request.get_json(), session=db.session)
        db.session.add(product)
        db.session.commit()
        return jsonify(product_schema.dump(product)), 201
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@product_api.get("/<int:product_id>")
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(product_schema.dump(product)), 200


@product_api.put("/<int:product_id>")
@product_api.patch("/<int:product_id>")
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    try:
        updated = product_schema.load(
            request.get_json(),
            instance=product,
            session=db.session,
            partial=True
        )
        db.session.commit()
        return jsonify(product_schema.dump(updated)), 200
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@product_api.delete("/<int:product_id>")
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return "", 204


@product_api.get("/category/<int:category_id>")
def get_products_by_category(category_id):
    products = Product.query.filter_by(category_id=category_id).all()
    return jsonify(product_list_schema.dump(products)), 200
