from flask import request, Blueprint
from services import (
    get_all_user,
    get_user_by_id,
    create_user,
    update_user,
    delete_user,
)
from utils import serialize_user, success_response, error_response, success_deleted_response, admin_required
from flask_jwt_extended import jwt_required, get_jwt_identity


user_bp = Blueprint("users", __name__, url_prefix="/users")


@user_bp.route("", methods=["GET"])
@admin_required
def handle_get_users():
    users = get_all_user()
    data = [serialize_user(user) for user in users]
    
    return success_response(data=data, status_code=200)


@user_bp.route("/<user_id>", methods=["GET"])
@jwt_required()
def handle_get_user(user_id):
    try:
        current_user_id = get_jwt_identity()
        current_user = get_user_by_id(current_user_id)
        if not current_user:
            return error_response(message="User not found", status_code=404)
        
        user = get_user_by_id(user_id)
        if not user:
            return error_response(message="User not found", status_code=404)
        
        if current_user.role != "admin" and str(user.id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)

        return success_response(data=serialize_user(user), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    

@user_bp.route("", methods=["POST"])
@admin_required
def handle_create_user():
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        new_user = create_user(
            name=payload.get("name"),
            email=payload.get("email"),
            password=payload.get("password")
        )
        
        return success_response(data=serialize_user(new_user), status_code=201)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@user_bp.route("/<user_id>", methods=["PUT"])
@jwt_required()
def handle_update_user(user_id):
    current_user_id = get_jwt_identity()
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
        
    try:
        current_user = get_user_by_id(current_user_id)
        if not current_user:
            return error_response(message="User not found", status_code=404)
        
        user = get_user_by_id(user_id)
        if not user:
            return error_response(message="User not found", status_code=404)
        
        if current_user.role != "admin" and str(user.id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)
        
        updated_user = update_user(
            user_id=user_id,
            name=payload.get("name"),
            email=payload.get("email"),
            password=payload.get("password")
        )
        if not updated_user:
            return error_response(message="User not found", status_code=404)
        
        return success_response(data=serialize_user(updated_user), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    

@user_bp.route("/<user_id>", methods=["DELETE"])
@jwt_required()
def handle_delete_user(user_id):
    current_user_id = get_jwt_identity()
        
    try:
        current_user = get_user_by_id(current_user_id)
        if not current_user:
            return error_response(message="User not found", status_code=404)
        
        user = get_user_by_id(user_id)
        if not user:
            return error_response(message="User not found", status_code=404)
        
        if current_user.role != "admin" and str(user.id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)
        
        is_deleted = delete_user(user_id)
        if not is_deleted:
            return error_response(message="User not found", status_code=404)
        
        return success_deleted_response(message="User deleted")
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)