from extensions import db
from models import OrderItem, Order, Product
from utils import to_uuid, validate_quantity
from sqlalchemy.exc import IntegrityError, DataError, SQLAlchemyError


def _recalculate_order_total(order):
    stmt = db.select(
        db.func.coalesce(
            db.func.sum(OrderItem.quantity * OrderItem.unit_price), 0
        )
    ).where(OrderItem.order_id == order.id)
    
    order.total_price = db.session.execute(stmt).scalar()


def get_order_items():
    stmt = db.select(OrderItem)
    return db.session.execute(stmt).scalars().all()


def get_order_item_by_id(order_item_id):
    parsed_order_item_id = to_uuid(order_item_id) if order_item_id else None
    if parsed_order_item_id is None:
        raise ValueError("Order item ID must be filled!")

    return db.session.get(OrderItem, parsed_order_item_id)


def get_order_items_by_order_id(order_id):
    parsed_order_id = to_uuid(order_id) if order_id else None
    if parsed_order_id is None:
        raise ValueError("Order ID must be filled!")

    order = db.session.get(Order, parsed_order_id)
    if not order:
        return None

    stmt = db.select(OrderItem).where(OrderItem.order_id == parsed_order_id).order_by(OrderItem.id.asc())

    return db.session.execute(stmt).scalars().all()


def create_order_item(order_id, product_id, quantity):
    parsed_order_id = to_uuid(order_id) if order_id else None
    if parsed_order_id is None:
        raise ValueError("Order ID must be filled!")
    parsed_product_id = to_uuid(product_id) if product_id else None
    if parsed_product_id is None:
        raise ValueError("Product ID must be filled!")
    
    try:
        order = db.session.scalar(db.select(Order).where(Order.id == parsed_order_id).with_for_update())
        if not order:
            raise ValueError("Order not found!")
        if order.status != "pending":
            raise ValueError("Cannot add items to a non-pending order!")
        
        product = db.session.scalar(db.select(Product).where(Product.id == parsed_product_id).with_for_update())
        if not product:
            raise ValueError("Product not found!")
        
        valid_quantity = validate_quantity(quantity)
        if product.stock < valid_quantity:
            raise ValueError("Insufficient product stock!")   
        
        existing_item = db.session.scalar(db.select(OrderItem).where(OrderItem.order_id == order.id, OrderItem.product_id == product.id))
        if existing_item:
            raise ValueError("Product already exists in this order!")
        
        new_order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=valid_quantity,
            unit_price=product.price
        )
        
        product.stock -= valid_quantity
        db.session.add(new_order_item)
        db.session.flush()
        _recalculate_order_total(order)
        
        db.session.commit()
        
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Failed to create order items due to database constraint!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Order item field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise

    return new_order_item


def update_order_item(order_item_id, product_id=None, quantity=None):
    try:
        order_item = get_order_item_by_id(order_item_id)
        if not order_item:
            return None
        
        order = db.session.scalar(db.select(Order).where(Order.id == order_item.order_id).with_for_update())
        if not order:
            return None
        if order.status != "pending":
            raise ValueError("Cannot update items in a non-pending order!")

        old_product = db.session.scalar(db.select(Product).where(Product.id == order_item.product_id).with_for_update())
        if not old_product:
            return None

        valid_quantity = validate_quantity(
            quantity if quantity is not None else order_item.quantity
        )
        
        new_product = old_product
        
        if product_id is not None:
            parsed_product_id = to_uuid(product_id)
            
            new_product = db.session.scalar(db.select(Product).where(Product.id == parsed_product_id).with_for_update())
            if not new_product:
                raise ValueError("Product not found!")
            
        if new_product.id != old_product.id:
            existing_item = db.session.scalar(db.select(OrderItem).where(OrderItem.order_id == order.id, OrderItem.product_id == new_product.id, OrderItem.id != order_item.id))

            if existing_item:
                raise ValueError("Product already exists in this order!")

        if new_product.id == old_product.id:
            quantity_difference = valid_quantity - order_item.quantity
            if quantity_difference > 0:
                if old_product.stock < quantity_difference:
                    raise ValueError("Insufficient product stock!")
                old_product.stock -= quantity_difference
            elif quantity_difference < 0:
                old_product.stock += abs(quantity_difference)

        else:
            if new_product.stock < valid_quantity:
                raise ValueError("Insufficient product stock!")

            old_product.stock += order_item.quantity
            new_product.stock -= valid_quantity

            order_item.product_id = new_product.id
            order_item.unit_price = new_product.price

        order_item.quantity = valid_quantity

        db.session.flush()
        _recalculate_order_total(order)
        db.session.commit()
        
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Failed to update order item due to database constraint!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Order item field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
        
    return order_item


def delete_order_item(order_item_id):
    order_item = get_order_item_by_id(order_item_id)
    if not order_item:
        return False
    
    order = db.session.scalar(db.select(Order).where(Order.id == order_item.order_id).with_for_update())
    if not order:
        return False
    if order.status != "pending":
        raise ValueError("Cannot delete items from a non-pending order!")
    
    product = db.session.scalar( db.select(Product).where(Product.id == order_item.product_id).with_for_update())
    if product is not None:
        product.stock += order_item.quantity

    db.session.delete(order_item)

    try:
        db.session.flush()
        
        if order is not None:
            _recalculate_order_total(order)
        db.session.commit()
        
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Failed to delete order item due to database constraint!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise

    return True