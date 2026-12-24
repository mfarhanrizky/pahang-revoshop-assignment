from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from services import (
    get_order_items_by_order_id,
    get_order_items,
    get_order_item_by_id,
    create_order_item,
    update_order_item,
    delete_order_item,
    get_user_by_id,
    get_order_by_id
)
from utils import serialize_order_item, success_response, success_deleted_response, error_response, admin_required


order_items_bp = Blueprint("order_items", __name__, url_prefix="/orders")


@order_items_bp.route("/order-items", methods=["GET"])
@admin_required
def handle_get_all_order_items():
    order_items = get_order_items()
    data = [serialize_order_item(order_item) for order_item in order_items]
    
    return success_response(data=data, status_code=200)


@order_items_bp.route("/<order_id>/items", methods=["GET"])
@jwt_required()
def handle_get_order_items(order_id):
    current_user_id = get_jwt_identity()
    current_user = get_user_by_id(current_user_id)
    if not current_user:
        return error_response(message="User not found", status_code=404)
    
    try:
        order = get_order_by_id(order_id)
        if order is None:
            return error_response(message="Order not found", status_code=404)
        
        if current_user.role != "admin" and str(order.user_id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)
        
        order_items = get_order_items_by_order_id(order.id)
        
        data = [serialize_order_item(order_item) for order_item in order_items]
        
        return success_response(data=data, status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    

@order_items_bp.route("/<order_id>/items/<order_item_id>", methods=["GET"])
@jwt_required()
def handle_get_order_items_by_id(order_id, order_item_id):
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
        
        order_item = get_order_item_by_id(order_item_id)
        if not order_item:
            return error_response(message="Order items not found", status_code=404)
        if order_item.order_id != order.id:
            return error_response(message="Order item not found", status_code=404)
        
        return success_response(data=serialize_order_item(order_item), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)


@order_items_bp.route("/<order_id>/items", methods=["POST"])
@jwt_required()
def handle_create_order_item(order_id):
    current_user_id = get_jwt_identity()
    current_user = get_user_by_id(current_user_id)
    if not current_user:
        return error_response(message="User not found", status_code=404)
    
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        order = get_order_by_id(order_id)
        if not order:
            return error_response(message="Order not found", status_code=404)
        if order.status != "pending":
            return error_response(message=("Order in process, cannot create order item"), status_code=409)
        
        if current_user.role != "admin" and str(order.user_id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)
        
        new_order_item = create_order_item(
            order_id=order_id,
            product_id=payload.get("product_id"),
            quantity=payload.get("quantity")
        )
        if not new_order_item:
            return error_response(message="Product or order not found", status_code=404)
        
        return success_response(data=serialize_order_item(new_order_item), status_code=201)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    
    
@order_items_bp.route("/<order_id>/items/<order_item_id>", methods=["PUT"])
@jwt_required()
def handle_update_order_item(order_id, order_item_id):
    current_user_id = get_jwt_identity()
    current_user = get_user_by_id(current_user_id)
    if not current_user:
        return error_response(message="User not found", status_code=404)
    
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload, dict):
        payload = {}
    
    try:
        order = get_order_by_id(order_id)
        if not order:
            return error_response(message="Order not found", status_code=404)
        if order.status != "pending":
            return error_response(message=("Order in process, cannot update order item"), status_code=409)
        
        if current_user.role != "admin" and str(order.user_id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)
        
        order_item = get_order_item_by_id(order_item_id)

        if not order_item or order_item.order_id != order.id:
            return error_response(message="Order item not found", status_code=404)
        
        updated_order_item = update_order_item(
            order_item_id=order_item_id,
            product_id=payload.get("product_id"),
            quantity=payload.get("quantity")
        )
        
        if not updated_order_item:
            return error_response(message="Product or order item not found", status_code=404)
        
        return success_response(data=serialize_order_item(updated_order_item), status_code=200)
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    

@order_items_bp.route("/<order_id>/items/<order_item_id>", methods=["DELETE"])
@jwt_required()
def handle_delete_order_item(order_id, order_item_id):
    current_user_id = get_jwt_identity()
    current_user = get_user_by_id(current_user_id)
    if not current_user:
        return error_response(message="User not found", status_code=404)
    
    try:
        order = get_order_by_id(order_id)
        if not order:
            return error_response(message="Order not found", status_code=404)
        if order.status != "pending":
            return error_response(message=("Order in process, cannot delete order item"), status_code=409)
        
        if current_user.role != "admin" and str(order.user_id) != current_user_id:
            return error_response(message="You are not authorized", status_code=403)
        
        order_item = get_order_item_by_id(order_item_id)

        if not order_item or order_item.order_id != order.id:
            return error_response(message="Order item not found", status_code=404)
        
        is_deleted = delete_order_item(order_item_id)
        if not is_deleted:
            return error_response(message="Order item not found", status_code=404)
        
        return success_deleted_response("Order item deleted")
    
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)