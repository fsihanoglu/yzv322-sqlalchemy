"""
YZV 322E - Applied Data Engineering
Schema reflection demo - reads existing db schema without manual model definitions.
Run main_demo.py first to create the database.
"""

from sqlalchemy import create_engine, inspect, MetaData

engine = create_engine("sqlite:///yzv322_demo.db", echo=False)
inspector = inspect(engine)

print("Tables in yzv322_demo.db:")
for tbl in inspector.get_table_names():
    print(f"\n  Table: {tbl}")
    for col in inspector.get_columns(tbl):
        nullable = "" if col["nullable"] else " NOT NULL"
        print(f"    {col['name']:<20} {col['type']}{nullable}")

    fks = inspector.get_foreign_keys(tbl)
    for fk in fks:
        print(f"    FK: {fk['constrained_columns']} -> {fk['referred_table']}.{fk['referred_columns']}")

# reflect tables and run a query without defining any model
meta = MetaData()
meta.reflect(bind=engine)

products_tbl = meta.tables["products"]
print("\nReflected query on 'products':")
with engine.connect() as conn:
    for row in conn.execute(products_tbl.select()).fetchall():
        print(f"  {dict(row._mapping)}")

print("\nReflection demo complete.")
