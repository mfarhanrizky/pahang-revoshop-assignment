from flask import Blueprint, request
from services import (
    get_all_product,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)
from utils import serialize_product, success_response, success_deleted_response, error_response, admin_required
from services.product_service import _UNSET


product_bp = Blueprint("products", __name__, url_prefix="/products")


@product_bp.route("", methods=["GET"])
def handle_get_all_product():
    all_product = get_all_product()
    data = [serialize_product(product) for product in all_product]
    
    return success_response(data=data, status_code=200)


@product_bp.route("/<product_id>", methods=["GET"])
def handle_get_product_by_id(product_id):
    try:
        product = get_product_by_id(product_id)
        if not product:
            return error_response(message="Product not found", status_code=404)
        
        return success_response(data=serialize_product(product), status_code=200)
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@product_bp.route("", methods=["POST"])
@admin_required
def handle_create_product():
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    try:
        new_product = create_product(
            category_id=payload.get("category_id"),
            name=payload.get("name"),
            description=payload.get("description"),
            price=payload.get("price"),
            stock=payload.get("stock")
        )
        
        return success_response(data=serialize_product(new_product), status_code=201)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@product_bp.route("/<product_id>", methods=["PUT"])
@admin_required
def handle_update_product(product_id):
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        updated_product = update_product(
            product_id=product_id,
            category_id=payload.get("category_id"),
            name=payload.get("name"),
            description=payload.get("description") if "description" in payload else _UNSET,
            price=payload.get("price"),
            stock=payload.get("stock")
        )
        if not updated_product:
            return error_response(message="Product not found", status_code=404)
        
        return success_response(data=serialize_product(updated_product), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@product_bp.route("/<product_id>", methods=["DELETE"])
@admin_required
def handle_delete_product(product_id):
    try:
        is_deleted = delete_product(product_id)
        if not is_deleted:
            return error_response(message="Product not found", status_code=404)
        
        return success_deleted_response(message="Product deleted")
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)