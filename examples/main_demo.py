"""
YZV 322E - Applied Data Engineering
SQLAlchemy ORM demo using SQLite
"""

from sqlalchemy import (
    create_engine, Column, Integer, String, Float,
    DateTime, ForeignKey, text
)
from sqlalchemy.orm import DeclarativeBase, relationship, Session
from sqlalchemy import func
from datetime import datetime


engine = create_engine("sqlite:///yzv322_demo.db", echo=False)
print("Engine created:", engine)


# --- Model definitions ---

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50))
    price = Column(Float, nullable=False)
    created = Column(DateTime, default=datetime.utcnow)

    order_items = relationship("OrderItem", back_populates="product")

    def __repr__(self):
        return f"<Product id={self.id} name='{self.name}' price={self.price}>"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    customer = Column(String(100), nullable=False)
    created = Column(DateTime, default=datetime.utcnow)

    items = relationship("OrderItem", back_populates="order")

    def __repr__(self):
        return f"<Order id={self.id} customer='{self.customer}'>"

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, default=1)

    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")


# create tables in the db
Base.metadata.create_all(engine)
print("Tables created:", list(Base.metadata.tables.keys()))


# --- Inserting sample data ---

with Session(engine) as session:
    # clear old data so the script can run multiple times
    session.execute(text("DELETE FROM order_items"))
    session.execute(text("DELETE FROM orders"))
    session.execute(text("DELETE FROM products"))
    session.commit()

    products = [
        Product(name="Laptop", category="Electronics", price=1299.99),
        Product(name="Headphones", category="Electronics", price=149.99),
        Product(name="Desk Chair", category="Furniture", price=349.50),
        Product(name="Notebook", category="Stationery", price=4.99),
        Product(name="Monitor", category="Electronics", price=499.00),
    ]
    session.add_all(products)
    session.flush()

    order1 = Order(customer="Alice")
    order2 = Order(customer="Bob")
    session.add_all([order1, order2])
    session.flush()

    session.add_all([
        OrderItem(order=order1, product=products[0], quantity=1),
        OrderItem(order=order1, product=products[1], quantity=2),
        OrderItem(order=order2, product=products[2], quantity=1),
        OrderItem(order=order2, product=products[3], quantity=5),
        OrderItem(order=order2, product=products[4], quantity=1),
    ])
    session.commit()
    print(f"Inserted {len(products)} products, 2 orders, 5 order items")


# --- Querying ---

with Session(engine) as session:
    print("\nAll products (sorted by price desc):")
    for p in session.query(Product).order_by(Product.price.desc()).all():
        print(f"  {p}")

    print("\nElectronics only:")
    for p in session.query(Product).filter(Product.category == "Electronics").all():
        print(f"  {p}")

    print("\nProducts under $200:")
    for p in session.query(Product).filter(Product.price < 200).all():
        print(f"  {p}")


# --- Aggregate: revenue per category ---

with Session(engine) as session:
    print("\nRevenue per category (price * quantity):")
    results = (
        session.query(
            Product.category,
            func.sum(Product.price * OrderItem.quantity).label("revenue")
        )
        .join(OrderItem, OrderItem.product_id == Product.id)
        .group_by(Product.category)
        .order_by(func.sum(Product.price * OrderItem.quantity).desc())
        .all()
    )
    for cat, rev in results:
        print(f"  {cat:<15} ${rev:,.2f}")


# --- Update example ---

with Session(engine) as session:
    laptop = session.query(Product).filter(Product.name == "Laptop").first()
    old = laptop.price
    laptop.price = 1199.99
    session.commit()
    print(f"\nUpdated Laptop price: ${old} -> ${laptop.price}")


# --- Delete example ---

with Session(engine) as session:
    notebook = session.query(Product).filter(Product.name == "Notebook").first()
    session.delete(notebook)
    session.commit()
    count = session.query(func.count(Product.id)).scalar()
    print(f"Deleted 'Notebook'. Remaining products: {count}")


# --- Raw SQL with text() ---

with Session(engine) as session:
    print("\nRaw SQL - top 3 most expensive:")
    rows = session.execute(
        text("SELECT name, price FROM products ORDER BY price DESC LIMIT 3")
    ).fetchall()
    for name, price in rows:
        print(f"  {name:<15} ${price}")

print("\nDone! Database saved to yzv322_demo.db")
