# SQLAlchemy - YZV 322E Tool Presentation

> **Student:** Muhammed Furkan Sihanoglu - 150220301  
> **Course:** YZV 322E Applied Data Engineering - Spring 2026  
> **Instructor:** Dr. Mehmet Tuncel - ITU Dept. of AI and Data Engineering

---

## 1. What is this tool?

SQLAlchemy is a Python SQL toolkit and ORM (Object-Relational Mapper). It was first released in 2006 and is open-source under the MIT license. It lets you work with databases like PostgreSQL, SQLite, and MySQL through Python code instead of writing raw SQL. You can use it at different levels - either with the high-level ORM for mapping classes to tables, or with the lower-level Core API for more direct SQL control.

---

## 2. Prerequisites

| Requirement | Version |
|---|---|
| OS | Windows 10+, macOS 12+, Ubuntu 22.04+ |
| Python | 3.10 or newer |
| pip | 23+ |
| Docker | 24+ (for PostgreSQL demo only) |
| Docker Compose | v2 (bundled with Docker Desktop) |

---

## 3. Installation

### 3a. Clone the repository

```bash
git clone https://github.com/fsihanoglu/yzv322-sqlalchemy.git
cd yzv322-sqlalchemy
```

### 3b. Create and activate a virtual environment

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3c. Install dependencies

```bash
pip install -r requirements.txt
```

### 3d. (Optional) Start PostgreSQL via Docker

```bash
cp .env.example .env
docker compose up -d
docker compose ps
```

pgAdmin is available at **http://localhost:5050**  
Login: `admin@yzv322.local` / `admin`

---

## 4. Running the examples

### SQLite demo (no Docker required)

```bash
python examples/main_demo.py
```

### Schema reflection demo (run after main_demo.py)

```bash
python examples/reflection_demo.py
```

### PostgreSQL demo (Docker must be running)

```bash
python examples/postgres_demo.py
```

---

## 5. Expected output

Running `main_demo.py` produces output similar to:

```
Engine created: Engine(sqlite:///yzv322_demo.db)
Tables created: ['products', 'orders', 'order_items']
Inserted 5 products, 2 orders, 5 order items

All products (sorted by price desc):
  <Product id=1 name='Laptop' price=1299.99>
  <Product id=5 name='Monitor' price=499.0>
  <Product id=3 name='Desk Chair' price=349.5>
  <Product id=2 name='Headphones' price=149.99>
  <Product id=4 name='Notebook' price=4.99>

Electronics only:
  <Product id=1 name='Laptop' price=1299.99>
  <Product id=2 name='Headphones' price=149.99>
  <Product id=5 name='Monitor' price=499.0>

Products under $200:
  <Product id=2 name='Headphones' price=149.99>
  <Product id=4 name='Notebook' price=4.99>

Revenue per category (price * quantity):
  Electronics     $1,948.97
  Furniture       $349.50
  Stationery      $24.95

Updated Laptop price: $1299.99 -> $1199.99
Deleted 'Notebook'. Remaining products: 4

Raw SQL - top 3 most expensive:
  Laptop          $1199.99
  Monitor         $499.0
  Desk Chair      $349.5

Done! Database saved to yzv322_demo.db
```

---

## 6. Repository structure

```
yzv322-sqlalchemy/
├── examples/
│   ├── main_demo.py        # Core ORM demo (SQLite)
│   ├── postgres_demo.py    # PostgreSQL connection demo
│   └── reflection_demo.py  # Schema reflection demo
├── docker-compose.yml      # PostgreSQL + pgAdmin stack
├── .env.example            # Environment variable template
├── requirements.txt        # Python dependencies
└── README.md
```

---

## 7. Course connection

SQLAlchemy is directly related to **Week 3 (PostgreSQL / pgAdmin)**. Instead of writing SQL queries by hand in pgAdmin, you can use SQLAlchemy to create tables, insert data, and run queries from Python. It also connects to **Apache Airflow** (Weeks 6-7) since Airflow uses SQLAlchemy internally for its own metadata database, and you can use it inside Airflow DAGs to read/write data from PostgreSQL.

---

## 8. AI usage disclosure

Claude (Anthropic) was used to help with structuring the ORM models and writing the aggregate query syntax. All generated code was reviewed, tested, and modified before being included in the project.
