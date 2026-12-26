from extensions import db
from models import Category
from utils import to_uuid
from sqlalchemy.exc import IntegrityError, DataError,SQLAlchemyError


def get_all_category():
    stmt = db.select(Category).order_by(Category.name.asc(), Category.id.asc())
    return db.session.execute(stmt).scalars().all()


def get_category_by_id(category_id):
    parsed_category_id = to_uuid(category_id)
    return db.session.get(Category, parsed_category_id)


def create_category(name, description=None):
    clean_name = name.strip() if isinstance(name, str) else ""
    if not clean_name:
        raise ValueError("Category name must be filled!")
    if len(clean_name) > 150:
        raise ValueError("Category name too long!")
    
    existing_name = db.session.scalar(db.select(Category).where(Category.name == clean_name))
    if existing_name is not None:
        raise ValueError("Category name already exists!")
    
    clean_desc = description.strip() if isinstance(description, str) else None
    
    new_category = Category(
            name=clean_name,
            description=clean_desc
        )
        
    db.session.add(new_category)
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Category name already exists!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Category field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return new_category


_UNSET = object()


def update_category(category_id, name=None, description=_UNSET):
    category = get_category_by_id(category_id)
    if not category:
        return None
    
    if name is not None:
        clean_name = name.strip() if isinstance(name, str) else ""
        if not clean_name:
            raise ValueError("Category name must be filled!")
        if len(clean_name) > 150:
            raise ValueError("Category name too long!")

        category.name = clean_name
    
    if description is not _UNSET:
        clean_desc = description.strip() if isinstance(description, str) else None
        
        category.description = clean_desc
        
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Category name already exists!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("Category field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return category


def delete_category(category_id):
    category = get_category_by_id(category_id)
    if not category:
        return False
    
    db.session.delete(category)
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Cannot delete category because it still has associated products!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise

    return True