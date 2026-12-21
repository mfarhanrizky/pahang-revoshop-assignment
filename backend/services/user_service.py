from models import User
from werkzeug.security import generate_password_hash
from extensions import db
from utils import to_uuid, is_valid_email
from sqlalchemy.exc import IntegrityError, DataError, SQLAlchemyError


def get_all_user():
    stmt = db.select(User).order_by(User.name.asc())
    return db.session.execute(stmt).scalars().all()


def get_user_by_id(user_id):
    parsed_user_id = to_uuid(user_id)
    return db.session.get(User, parsed_user_id)


def create_user(name, email, password):
    clean_name = name.strip() if isinstance(name, str) else ""
    if not clean_name:
        raise ValueError("User name must be filled!")
    if len(clean_name) > 150:
        raise ValueError("Name length too long!")
    
    clean_email = email.strip().lower() if isinstance(email, str) else ""
    if not clean_email:
        raise ValueError("Email must be filled!")
    if len(clean_email) > 255:
        raise ValueError("Email length too long!")
    if not is_valid_email(clean_email):
        raise ValueError("Email format is not valid!")
    
    if not isinstance(password, str) or not password.strip():
        raise ValueError("Password must not be blank!")
    if len(password) < 6:
        raise ValueError("Password must be at least 6 characters!")
    
    existing_user = db.session.scalar(db.select(User).where(User.email == clean_email))
    if existing_user is not None:
        raise ValueError("Email already registered!")
    
    hashed_password = generate_password_hash(password)
    
    new_user = User(
        name=clean_name,
        email=clean_email,
        password_hash=hashed_password
    )
    db.session.add(new_user)
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Email already registered!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("User field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return new_user


def update_user(user_id, name=None, email=None, password=None):
    user = get_user_by_id(user_id)
    if not user:
        return None
    
    if name is not None:
        clean_name = name.strip() if isinstance(name, str) else ""
        if not clean_name:
            raise ValueError("User name must be filled!")
        if len(clean_name) > 150:
            raise ValueError("Name length too long!")
        
        user.name = clean_name
    
    if email is not None:
        clean_email = email.strip().lower() if isinstance(email, str) else ""
        if not clean_email:
            raise ValueError("Email must be filled!")
        if len(clean_email) > 255:
            raise ValueError("Email length too long!")
        if not is_valid_email(clean_email):
            raise ValueError("Email format is not valid!")
        
        existing_user = db.session.scalar(db.select(User).where(User.email == clean_email, User.id != user.id))
        if existing_user is not None:
            raise ValueError("Email already registered!")
        
        user.email = clean_email
    
    if password is not None:
        if not isinstance(password, str) or not password.strip():
            raise ValueError("Password must not be blank!")
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters!")
        hashed_password = generate_password_hash(password)
        user.password_hash = hashed_password
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("User email already exists!") from exc
    except DataError as exc:
        db.session.rollback()
        raise ValueError("User field value is out of range or too long!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return user


def delete_user(user_id):
    user = get_user_by_id(user_id)
    if not user:
        return False
    
    db.session.delete(user)
    
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise ValueError("Cannot delete user because it still has associated orders!") from exc
    except SQLAlchemyError:
        db.session.rollback()
        raise
    
    return True