def serialize_user(user):
    return {
        "id": str(user.id),
        "name": user.name,
        "email": user.email,
        "created_at": (user.created_at.isoformat() if user.created_at else None),
        "role": user.role,
    }
