from flask import request, Blueprint
from services import register_user, login_user, get_user_by_id
from utils import success_response, error_response, serialize_user
from flask_jwt_extended import jwt_required, get_jwt_identity


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["POST"])
def handle_register_user():
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        new_user = register_user(
            name=payload.get("name"),
            email=payload.get("email"),
            password=payload.get("password")
        )

        return success_response(data=serialize_user(new_user), status_code=201)
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@auth_bp.route("/login", methods=["POST"])
def handle_login_user():
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        result_login = login_user(
            email=payload.get("email"),
            password=payload.get("password")
        )
        access_token = result_login["access_token"]
        user = serialize_user(result_login["user"])
        
        return success_response(
            data={
                "access_token": access_token,
                "user": user
            }, 
            status_code=200
        )
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    

@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def handle_get_me():
    current_user_id = get_jwt_identity()
    
    try:
        user = get_user_by_id(current_user_id)
        if not user:
            return error_response(message="User not found", status_code=404)
        
        return success_response(data=serialize_user(user), status_code=200)
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)