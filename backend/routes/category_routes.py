from flask import request, Blueprint
from services import (
    get_all_category,
    get_category_by_id,
    create_category,
    update_category,
    delete_category
)
from services.category_service import _UNSET
from utils import serialize_category, success_response, success_deleted_response, error_response, admin_required


category_bp = Blueprint("categories", __name__, url_prefix="/categories")


@category_bp.route("", methods=["GET"])
def handle_get_categories():
    all_category = get_all_category()
    data = [serialize_category(category) for category in all_category]
    
    return success_response(data=data, status_code=200)


@category_bp.route("/<category_id>", methods=["GET"])
def handle_get_category(category_id):
    try:
        category = get_category_by_id(category_id)
        if not category:
            return error_response(message="Category not found", status_code=404)
        
        return success_response(data=serialize_category(category), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@category_bp.route("", methods=["POST"])
@admin_required
def handle_create_category():
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}

    try:
        new_category = create_category(
            name=payload.get("name"),
            description=payload.get("description")
        )
        
        return success_response(data=serialize_category(new_category), status_code=201)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    
    
@category_bp.route("/<category_id>", methods=["PUT"])
@admin_required
def handle_update_category(category_id):
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        updated_category = update_category(
            category_id=category_id,
            name=payload.get("name"),
            description=payload.get("description") if "description" in payload else _UNSET
        )
        
        if not updated_category:
            return error_response(message="Category not found", status_code=404)
        
        return success_response(data=serialize_category(updated_category), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@category_bp.route("/<category_id>", methods=["DELETE"])
@admin_required
def handle_delete_category(category_id):
    try:
        is_deleted = delete_category(category_id)
        if not is_deleted:
            return error_response(message="Category not found", status_code=404)
        
        return success_deleted_response(message="Category deleted")
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    