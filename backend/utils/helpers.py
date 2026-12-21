import uuid
from flask import jsonify


def to_uuid(value):
    if isinstance(value, uuid.UUID):
        return value
    
    try:
        return uuid.UUID(str(value))
    except (ValueError, AttributeError, TypeError) as exc:
        raise ValueError("Format ID not valid!") from exc
    

def success_response(data=None, status_code=200):
    return jsonify({
        "status": "success",
        "data": data,
    }), status_code
    

def success_deleted_response(message):
    return jsonify({
        "status": "success",
        "message": message,
    }), 200
    

def error_response(message=None, status_code=400):
    return jsonify({
        "status": "error",
        "message": message,
    }), status_code