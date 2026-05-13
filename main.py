from fastapi import FastAPI
from database import engine, Base
from routers import pancing_item_router

# -- ENTRY POINT (Main) --
# Tanggung Jawab: Titik awal jalannya aplikasi.
# Di sini kita membuat instance FastAPI, menghubungkan router, dan menginisialisasi database.

# Membuat semua tabel di database secara otomatis saat aplikasi dimulai.
# SQLAlchemy akan melihat model yang mewarisi class 'Base' dan membuatkan tabel di SQLite.
Base.metadata.create_all(bind=engine)

# Inisialisasi framework FastAPI
app = FastAPI(
    title="PancingItem CRUD API",
    description="Contoh aplikasi CRUD dengan arsitektur Clean/Layered menggunakan FastAPI",
    version="1.0.0"
)

# Mendaftarkan (Include) router dari file routers/pancing_item_router.py
app.include_router(pancing_item_router.router)

@app.get("/")
def root():
    """
    Endpoint root / kesehatan (health check).
    Cukup mengembalikan sapaan untuk memastikan server menyala.
    """
    return {"message": "Selamat datang di API PancingItem. Buka /docs untuk melihat dokumentasi interaktif (Swagger UI)."}
