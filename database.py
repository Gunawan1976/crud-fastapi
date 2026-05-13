from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Konfigurasi URL database SQLite. File database akan dibuat secara otomatis dengan nama 'sql_app.db'
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"

# Engine adalah titik awal untuk koneksi SQLAlchemy.
# connect_args={"check_same_thread": False} diperlukan khusus untuk SQLite di FastAPI karena satu request bisa menggunakan thread yang berbeda.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal adalah kelas pembuat instance sesi database (DB session) yang akan dipakai pada tiap request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base akan diwarisi oleh setiap model ORM kita
Base = declarative_base()

def get_db():
    """
    Dependency function untuk mendapatkan session database.
    Yield digunakan agar session otomatis di-close setelah request selesai (lifecycle management).
    Ini adalah contoh Dependency Injection di FastAPI.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
