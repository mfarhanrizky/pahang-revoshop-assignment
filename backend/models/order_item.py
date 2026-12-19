import uuid
from extensions import db


class OrderItem(db.Model):
    __tablename__ = "order_items"
    
    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4,
        server_default=db.text("gen_random_uuid()"),
    )
    order_id = db.Column(
        db.Uuid,
        db.ForeignKey(
            "orders.id",
            name="fk_order_id",
            onupdate="CASCADE",
            ondelete="CASCADE"
        ),
        nullable=False,
    )
    product_id = db.Column(
        db.Uuid,
        db.ForeignKey(
            "products.id",
            name="fk_product_id",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Numeric(12, 2), nullable=False)
    
    order = db.relationship("Order", back_populates="order_items")
    product = db.relationship("Product", back_populates="order_items")

    __table_args__ = (
        db.UniqueConstraint("order_id", "product_id", name="unq_order_product"),
        db.CheckConstraint("quantity > 0", name="check_quantity"),
        db.CheckConstraint("unit_price >= 0", name="check_unit_price"),
    )