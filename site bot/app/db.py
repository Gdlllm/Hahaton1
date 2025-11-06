import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

# 'sqlite' сейчас. Когда первый сделает Postgres — поменяешь на 'postgres'.
BACKEND = os.getenv("DB_BACKEND", "sqlite").strip().lower()

if BACKEND == "postgres":
    dsn = (
        f"postgresql+psycopg2://{os.getenv('PGUSER')}:{os.getenv('PGPASSWORD')}@"
        f"{os.getenv('PGHOST')}:{os.getenv('PGPORT')}/{os.getenv('PGDATABASE')}"
    )
    engine = create_engine(dsn, future=True, pool_pre_ping=True)
else:
    sqlite_path = os.getenv("SQLITE_PATH", "local.db")
    dsn = f"sqlite:///{sqlite_path}"
    engine = create_engine(dsn, future=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()
