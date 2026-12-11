import uuid
from extensions import db


order_items = db.Table(
    "order_items",
    db.metadata,
    db.Column(
        "id",
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4,
        server_default=db.text("gen_random_uuid()"),
    ),
    db.Column(
        "order_id",
        db.Uuid,
        db.ForeignKey(
            "orders.id",
            name="fk_order_id",
            onupdate="CASCADE",
            ondelete="CASCADE",
        ),
        nullable=False,
    ),
    db.Column(
        "product_id",
        db.Uuid,
        db.ForeignKey(
            "products.id",
            name="fk_product_id",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    ),
    db.Column("quantity", db.Integer, nullable=False),
    db.Column("unit_price", db.Numeric(12, 2), nullable=False),

    db.UniqueConstraint(
        "order_id", "product_id", name="unq_order_product"
    ),
    db.CheckConstraint("quantity > 0", name="check_quantity"),
    db.CheckConstraint("unit_price >= 0", name="check_unit_price"),
)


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

    orders = db.relationship("Order", back_populates="user")


class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4,
        server_default=db.text("gen_random_uuid()"),
    )
    user_id = db.Column(
        db.Uuid,
        db.ForeignKey(
            "users.id",
            name="fk_user_id",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )
    total_price = db.Column(db.Numeric(12, 2), nullable=False)
    status = db.Column(
        db.String(20),
        nullable=False,
        server_default=db.text("'pending'"),
    )
    ordered_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now(),
    )

    user = db.relationship("User", back_populates="orders")
    products = db.relationship(
        "Product",
        secondary=order_items,
        back_populates="orders",
    )

    __table_args__ = (
        db.CheckConstraint(
            "total_price >= 0",
            name="check_orders_total_price",
        ),
        db.CheckConstraint(
            "status IN ('pending', 'processing', 'shipped', 'delivered', 'cancelled')",
            name="check_orders_status",
        ),
    )


class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4,
        server_default=db.text("gen_random_uuid()"),
    )
    name = db.Column(db.String(150), nullable=False, unique=True)
    description = db.Column(db.Text)
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now(),
    )

    products = db.relationship("Product", back_populates="category")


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
    orders = db.relationship(
        "Order",
        secondary=order_items,
        back_populates="products",
    )

    __table_args__ = (
        db.CheckConstraint("price >= 0", name="check_products_price"),
        db.CheckConstraint("stock >= 0", name="check_products_stock"),
    )