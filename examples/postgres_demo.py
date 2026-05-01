"""
YZV 322E - Applied Data Engineering
SQLAlchemy + PostgreSQL demo
Requires: docker compose up -d
"""

import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://yzv_user:yzv_pass@localhost:5432/yzv_db"
)

engine = create_engine(DB_URL, echo=False)

try:
    with Session(engine) as session:
        version = session.execute(text("SELECT version()")).scalar()
        print("Connected to PostgreSQL!")
        print("  Version:", version)

        session.execute(text("""
            CREATE TABLE IF NOT EXISTS demo_pg (
                id   SERIAL PRIMARY KEY,
                msg  TEXT NOT NULL
            )
        """))
        session.execute(text("INSERT INTO demo_pg (msg) VALUES ('Hello from SQLAlchemy!')"))
        session.execute(text("INSERT INTO demo_pg (msg) VALUES ('Running on PostgreSQL via Docker')"))
        session.commit()

        rows = session.execute(text("SELECT id, msg FROM demo_pg")).fetchall()
        print("\ndemo_pg rows:")
        for row in rows:
            print(f"  id={row.id}  msg={row.msg}")

        session.execute(text("DROP TABLE demo_pg"))
        session.commit()
        print("\nClean-up done. PostgreSQL demo complete.")

except Exception as e:
    print(f"Connection failed: {e}")
    print("Make sure Docker containers are running: docker compose up -d")
