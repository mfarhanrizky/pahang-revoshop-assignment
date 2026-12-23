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
        "created_at": category.created_at.isoformat() if category.created_at else None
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