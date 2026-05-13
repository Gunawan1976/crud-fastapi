from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from schemas.pancing_item import PancingItemCreate, PancingItemUpdate, PancingItemResponse
from services.pancing_item_service import PancingItemService

# -- LAYER ROUTER (Controllers) --
# Tanggung Jawab: Mendefinisikan titik masuk (endpoints) dari API REST kita.
# Router hanya mengatur routing HTTP (GET, POST, dll), menerima request, dan mengembalikan response.
# Ia menggunakan fitur Depends() FastAPI untuk meminta dependency (seperti database session),
# lalu meneruskan data ke layer Service.

router = APIRouter(
    prefix="/pancing-items",
    tags=["Pancing Items"]
)

def get_pancing_service(db: Session = Depends(get_db)) -> PancingItemService:
    """
    Dependency function untuk menginisialisasi Service layer.
    Fungsi ini otomatis akan dipanggil oleh FastAPI setiap kali endpoint kita memiliki argumen:
    service: PancingItemService = Depends(get_pancing_service)
    Ini mempermudah penyuntikan (Dependency Injection) service beserta session DB-nya.
    """
    return PancingItemService(db_session=db)

@router.post("/", response_model=PancingItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    item: PancingItemCreate, 
    service: PancingItemService = Depends(get_pancing_service)
):
    """
    Endpoint POST untuk membuat (Create) PancingItem baru.
    Menerima body request berbentuk JSON (divalidasi oleh PancingItemCreate).
    Lalu memanggil method create_item dari layer service.
    """
    return service.create_item(item)

@router.get("/", response_model=List[PancingItemResponse])
def read_items(
    skip: int = 0, 
    limit: int = 100, 
    service: PancingItemService = Depends(get_pancing_service)
):
    """
    Endpoint GET untuk mengambil (Read) daftar semua PancingItem.
    Menerima query parameter skip dan limit untuk fungsi pagination.
    """
    return service.get_all_items(skip=skip, limit=limit)

@router.get("/{item_id}", response_model=PancingItemResponse)
def read_item(
    item_id: int, 
    service: PancingItemService = Depends(get_pancing_service)
):
    """
    Endpoint GET untuk mengambil (Read) satu PancingItem berdasarkan ID.
    """
    return service.get_item_or_404(item_id)

@router.put("/{item_id}", response_model=PancingItemResponse)
def update_item(
    item_id: int, 
    item_update: PancingItemUpdate, 
    service: PancingItemService = Depends(get_pancing_service)
):
    """
    Endpoint PUT untuk memperbarui (Update) data PancingItem yang sudah ada berdasarkan ID.
    Menerima ID dari URL dan body JSON baru dari client.
    """
    return service.update_item(item_id, item_update)

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
    item_id: int, 
    service: PancingItemService = Depends(get_pancing_service)
):
    """
    Endpoint DELETE untuk menghapus PancingItem berdasarkan ID.
    Mengembalikan status 204 No Content jika sukses (tanpa response body).
    """
    service.delete_item(item_id)
    return None
