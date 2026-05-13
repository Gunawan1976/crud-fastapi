from pydantic import BaseModel, Field

# -- LAYER SCHEMAS (Pydantic) --
# Tanggung Jawab: Validasi tipe data yang masuk (request) dan mengatur bentuk data yang keluar (response).
# Schema memisahkan representasi data API (JSON) dari representasi data Database (ORM SQLAlchemy).

class PancingItemBase(BaseModel):
    """
    Skema dasar yang menampung field yang sama untuk operasi read/write.
    """
    name: str = Field(..., description="Nama dari alat pancing")
    quantity: int = Field(..., ge=0, description="Jumlah stok, tidak boleh negatif")
    size: str = Field(..., description="Ukuran dari item, misal: 'Kecil', 'Sedang', 'Besar'")

class PancingItemCreate(PancingItemBase):
    """
    Skema yang digunakan HANYA saat client melakukan POST request (Create).
    Kita mewarisi semua dari PancingItemBase. Jika ada field khusus saat create, bisa ditambah di sini.
    """
    pass

class PancingItemUpdate(PancingItemBase):
    """
    Skema yang digunakan saat client melakukan PUT request (Update).
    """
    pass

class PancingItemResponse(PancingItemBase):
    """
    Skema yang digunakan untuk memformat response ke client.
    Kita menambahkan field 'id' karena database akan otomatis men-generate ID.
    """
    id: int

    class Config:
        # from_attributes (dulunya orm_mode=True) memberitahu Pydantic untuk membaca data meskipun
        # itu bukan dictionary (melainkan instance dari ORM model).
        from_attributes = True
