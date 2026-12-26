def serialize_user(user):
    return {
        "id": str(user.id),
        "name": user.name,
        "email": user.email,
        "created_at": (user.created_at.isoformat() if user.created_at else None),
        "role": user.role,
    }


def serialize_category(category):
    return {
        "id": str(category.id),
        "name": category.name,
        "description": category.description,
        "created_at": category.created_at.isoformat() if category.created_at else None,
        "products": [serialize_product(product) for product in category.products]
    }
    

def serialize_product(product):
    return {
        "id": str(product.id),
        "category_id": str(product.category_id),
        "name": product.name,
        "description": product.description,
        "price": float(product.price) if product.price is not None else None,
        "stock": int(product.stock),
        "created_at": product.created_at.isoformat() if product.created_at else None
    }


def serialize_order(order):
    return {
        "id": str(order.id),
        "user_id": str(order.user_id),
        "total_price": float(order.total_price) if order.total_price is not None else None,
        "status": order.status,
        "ordered_at": order.ordered_at.isoformat() if order.ordered_at else None,
        "items": [serialize_order_item(order_item) for order_item in order.order_items]
    }


def serialize_order_item(order_item):
    return {
        "id": str(order_item.id),
        "order_id": str(order_item.order_id),
        "product_id": str(order_item.product_id),
        "quantity": int(order_item.quantity) if order_item.quantity is not None else None,
        "unit_price": float(order_item.unit_price) if order_item.unit_price is not None else None,
        "product": serialize_product(order_item.product) if order_item.product else None
    }