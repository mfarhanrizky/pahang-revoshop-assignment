from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from .helpers import error_response



def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        current_user_id = get_jwt_identity()
        from services.user_service import get_user_by_id

        try:
            user = get_user_by_id(current_user_id)
            if not user:
                return error_response(message="User not found", status_code=404)
            
        
            if user.role != "admin":
                return error_response(message="Admin access required", status_code=403)
            
            return fn(*args, **kwargs)
        except ValueError as exc:
            return error_response(message=str(exc), status_code=400)
    
    return wrapper