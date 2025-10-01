from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from models import db, Category
from schemas import CategorySchema

category_api = Blueprint("category_api", __name__, url_prefix="/api/categories")

category_schema = CategorySchema()
category_list_schema = CategorySchema(many=True)


@category_api.get("/")
def list_categories():
    return jsonify(category_list_schema.dump(Category.query.all())), 200


@category_api.post("/")
def create_category():
    try:
        category = category_schema.load(request.get_json(), session=db.session)
        db.session.add(category)
        db.session.commit()
        return jsonify(category_schema.dump(category)), 201
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@category_api.get("/<int:category_id>")
def get_category(category_id):
    category = Category.query.get_or_404(category_id)
    return jsonify(category_schema.dump(category)), 200


@category_api.put("/<int:category_id>")
@category_api.patch("/<int:category_id>")
def update_category(category_id):
    category = Category.query.get_or_404(category_id)
    try:
        updated = category_schema.load(
            request.get_json(),
            instance=category,
            session=db.session,
            partial=True
        )
        db.session.commit()
        return jsonify(category_schema.dump(updated)), 200
    except ValidationError as err:
        return jsonify({"error": err.messages}), 400


@category_api.delete("/<int:category_id>")
def delete_category(category_id):
    category = Category.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()
    return "", 204
