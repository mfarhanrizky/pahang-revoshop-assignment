from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from services import (
    get_all_order,
    get_order_by_id,
    create_order,
    update_order,
    delete_order,
    get_all_order_by_user_id,
    get_user_by_id
)
from utils import serialize_order, success_response, success_deleted_response, error_response, admin_required


order_bp = Blueprint("orders", __name__, url_prefix="/orders")


@order_bp.route("", methods=["GET"])
@jwt_required()
def handle_get_orders_by_user_id():
    current_user_id = get_jwt_identity()
    current_user = get_user_by_id(current_user_id)
    if not current_user:
            return error_response(message="User not found", status_code=404)
        
    if current_user.role == "admin":
        orders = get_all_order()
    else:
        orders = get_all_order_by_user_id(current_user_id)
        if orders is None:
            return error_response(message="User not found", status_code=404)
        
    data = [serialize_order(order) for order in orders]
        
    return success_response(data=data, status_code=200)


@order_bp.route("/<order_id>", methods=["GET"])
@jwt_required()
def handle_get_order(order_id):
    current_user_id = get_jwt_identity()
    current_user = get_user_by_id(current_user_id)
    if not current_user:
        return error_response(message="User not found", status_code=404)
    
    try:
        order = get_order_by_id(order_id)
        if not order:
            return error_response(message="Order not found", status_code=404)
        
        if current_user.role != "admin" and str(order.user_id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)
        
        return success_response(data=serialize_order(order))
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@order_bp.route("", methods=["POST"])
@jwt_required()
def handle_create_order():
    current_user_id = get_jwt_identity()
    current_user = get_user_by_id(current_user_id)
    if not current_user:
            return error_response(message="User not found", status_code=404)
    
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        new_order = create_order(
            user_id=current_user_id,
            items=payload.get("items")
        )
        if new_order is None:
            return error_response(message="User not found", status_code=404)
        
        return success_response(data=serialize_order(new_order), status_code=201)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    

@order_bp.route("/<order_id>", methods=["PUT"])
@admin_required
def handle_update_order(order_id):    
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        updated_order = update_order(
            order_id=order_id,
            status=payload.get("status")
        )
        
        if updated_order is None:
            return error_response(message="Order not found", status_code=404)
        
        return success_response(data=serialize_order(updated_order), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    

@order_bp.route("/<order_id>", methods=["DELETE"])
@admin_required
def handle_delete_order(order_id):
    try:    
        is_deleted = delete_order(order_id)
        if is_deleted is None:
            return error_response(message="Order not found", status_code=404)
        
        if not is_deleted:
            return error_response(message="Order in process and cannot be cancelled", status_code=409)
        
        return success_deleted_response(message="Order deleted")
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)