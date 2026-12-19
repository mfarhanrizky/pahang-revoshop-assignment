import uuid
from extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4,
        server_default=db.text("gen_random_uuid()"),
    )
    username = db.Column("name", db.String(150), nullable=False)
    email = db.Column(db.String(255), nullable=False, unique=True)
    password_hash = db.Column(db.Text, nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now(),
    )

    role = db.Column(
        db.String(20),
        nullable=False,
        server_default=db.text("'customer'"),
    )

    orders = db.relationship("Order", back_populates="user", passive_deletes="all")