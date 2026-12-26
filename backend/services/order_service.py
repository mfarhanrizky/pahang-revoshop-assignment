from extensions import db
from models import Order, User, OrderItem, Product
from utils import to_uuid, validate_total_price, validate_status
from sqlalchemy.exc import IntegrityError, DataError, SQLAlchemyError
from decimal import Decimal


def get_all_order():
    stmt = db.select(Order).order_by(Order.ordered_at.desc())
    return db.session.execute(stmt).scalars().all()


def get_all_order_by_user_id(user_id):
    parsed_user_id = to_uuid(user_id) if user_id else None
    if not parsed_user_id:
        raise ValueError("User ID must be filled!")
    
    user = db.session.get(User, parsed_user_id)
    if not user:
        return None
    
    stmt = db.select(Order).where(Order.user_id == parsed_user_id).order_by(Order.ordered_at.desc())
    return db.session.execute(stmt).scalars().all()


def get_order_by_id(order_id):
    parsed_order_id = to_uuid(order_id)
    return db.session.get(Order, parsed_order_id)


def create_order(user_id, items):
    parsed_user_id = to_uuid(user_id)
    user = db.session.get(User, parsed_user_id)
    if not user:
        raise ValueError("User not found!")
    
    if not isinstance(items, list) or len(items) == 0:
        raise ValueError("Items is not valid or empty!")
    
    validated_items = []
    seen_product_ids = set()
    
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Item is not valid!")
        
        parsed_item_product_id = to_uuid(item.get("product_id"))
        if parsed_item_product_id in seen_product_ids:
            raise ValueError("Duplicate product_id in order items!")
        
        item_quantity = item.get("quantity")
        if isinstance(item_quantity, bool) or not isinstance(item_quantity, int) or item_quantity <= 0:
            raise ValueError("Item quantity not valid!")
        
        seen_product_ids.add(parsed_item_product_id)
        validated_items.append((parsed_item_product_id, item_quantity))
        
    validated_items.sort(key=lambda item: item[0])
    
    try:
        total_price = Decimal("0.00")
        new_order = Order(
            user_id=parsed_user_id,
            total_price=total_price,
            status="pending"
        )
        db.session.add(new_order)
        db.session.flush()
        
        for product_id, quantity in validated_items:
            product = db.session.scalar(db.select(Product).where(Product.id == product_id).with_for_update())
            if not product:
                raise ValueError("Product not found!")
            
            if product.stock < quantity:
                raise ValueError(f"Insufficient stock for {product.name}!")
            
            product.stock -= quantity
            new_order_item = OrderItem(
                order_id=new_order.id,
                product_id=product.id,
                unit_price=product.price,
                quantity=quantity,
            )
            db.session.add(new_order_item)
            
            total_price += product.price * quantity
            
        new_order.total_price = total_price
        
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Failed to create order due to database constraint!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Order field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return new_order


def update_order(order_id, status=None):
    order = get_order_by_id(order_id)
    if not order:
        return None
        
    if status is not None:
        clean_status = validate_status(status)
        order.status = clean_status
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Failed to update order due to database constraint!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Order field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
        
    return order



def delete_order(order_id):
    order = get_order_by_id(order_id)
    if not order:
        return None
    
    if order.status != "pending":
        return False
    
    try:
        for order_item in order.order_items:
            product = db.session.scalar(db.select(Product).where(Product.id == order_item.product_id).with_for_update())
            if product:
                product.stock += order_item.quantity

        db.session.delete(order)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return True

    
    