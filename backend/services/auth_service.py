from extensions import db
from models import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from sqlalchemy.exc import IntegrityError, DataError, SQLAlchemyError
from utils import is_valid_email


def register_user(name, email, password):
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


def login_user(email, password):
    clean_email = email.strip().lower() if isinstance(email, str) else ""
    if not clean_email:
        raise ValueError("Email must be filled!")
    
    if not isinstance(password, str) or not password:
        raise ValueError("Password required!")
    
    user = db.session.scalar(db.select(User).where(User.email == clean_email))
    
    if user is None or not check_password_hash(user.password_hash, password):
        raise ValueError("Invalid email or password!")
    
    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role}
    )
    
    return {
        "access_token": access_token,
        "user": user
    }