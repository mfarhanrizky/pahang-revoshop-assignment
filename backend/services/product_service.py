from extensions import db
from models import Product, Category
from utils import to_uuid, validate_name, validate_description, validate_price, validate_stock
from sqlalchemy.exc import IntegrityError, DataError, SQLAlchemyError


_UNSET = object()


def get_all_product():
    stmt = db.select(Product).order_by(Product.name.asc(), Product.id.asc())
    return db.session.execute(stmt).scalars().all()


def get_product_by_id(product_id):
    parsed_product_id = to_uuid(product_id)
    return db.session.get(Product, parsed_product_id)


def create_product(category_id, name, description, price, stock):
    parsed_category_id = to_uuid(category_id) if category_id else None
    if not parsed_category_id:
        raise ValueError("Category ID must be filled!")
    category = db.session.get(Category, parsed_category_id)
    if not category:
        raise ValueError("Category not found!")
    
    clean_name = validate_name(name)
    clean_desc = validate_description(description)
    valid_price = validate_price(price)
    valid_stock = validate_stock(stock)
    
    new_product = Product(
        category_id=parsed_category_id,
        name=clean_name,
        description=clean_desc,
        price=valid_price,
        stock=valid_stock
    )
    db.session.add(new_product)
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Failed to create product due to database constraint!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Product field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return new_product


def update_product(product_id, category_id=None, name=None, description=_UNSET, price=None, stock=None):
    product = get_product_by_id(product_id)
    if not product:
        return None
    
    if category_id is not None:
        parsed_category_id = to_uuid(category_id)
        category = db.session.get(Category, parsed_category_id)
        if not category:
            raise ValueError("Category not found!")
        
        product.category_id = parsed_category_id
        
    if name is not None:
        clean_name = validate_name(name)
        product.name = clean_name
    
    if description is not _UNSET:
        clean_desc = validate_description(description)
        product.description = clean_desc
    
    if price is not None:
        valid_price = validate_price(price)
        product.price = valid_price
    
    if stock is not None:
        valid_stock = validate_stock(stock)
        product.stock = valid_stock
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Failed to update product due to database constraint!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Product field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return product


def delete_product(product_id):
    product = get_product_by_id(product_id)
    if not product:
        return False
    
    db.session.delete(product)
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Cannot delete product because it still has associated order items!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return True