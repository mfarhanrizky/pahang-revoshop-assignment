import uuid
from extensions import db


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4,
        server_default=db.text("gen_random_uuid()"),
    )
    category_id = db.Column(
        db.Uuid,
        db.ForeignKey(
            "categories.id",
            name="fk_category_id",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )
    name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Numeric(12, 2), nullable=False)
    stock = db.Column(
        db.Integer,
        nullable=False,
        server_default=db.text("0"),
    )
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now(),
    )

    category = db.relationship("Category", back_populates="products")
    order_items = db.relationship("OrderItem", back_populates="product", passive_deletes="all")

    __table_args__ = (
        db.CheckConstraint("price >= 0", name="check_products_price"),
        db.CheckConstraint("stock >= 0", name="check_products_stock"),
    )