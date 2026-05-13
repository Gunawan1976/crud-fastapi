from sqlalchemy.orm import Session
from fastapi import HTTPException
from repositories.pancing_item_repo import PancingItemRepository
from schemas.pancing_item import PancingItemCreate, PancingItemUpdate
from models.pancing_item import PancingItem

# -- LAYER SERVICE --
# Tanggung Jawab: Menyimpan logika bisnis (Business Logic).
# Service layer berfungsi sebagai jembatan antara Router (HTTP) dan Repository (Database).
# Di sinilah kita meletakkan validasi kompleks, kalkulasi, pemanggilan API eksternal, dan penanganan error domain (seperti 404 Not Found).

class PancingItemService:
    def __init__(self, db_session: Session):
        """
        Constructor service.
        Menginisialisasi layer Repository dengan menyuntikkan (injecting) database session.
        """
        self.repo = PancingItemRepository(session=db_session)

    def get_item_or_404(self, item_id: int) -> PancingItem:
        """
        Fungsi helper/bisnis untuk mengambil item dari repository.
        Jika data tidak ditemukan di database, maka langsung melempar error HTTP 404 ke client.
        """
        item = self.repo.get_by_id(item_id)
        if not item:
            raise HTTPException(status_code=404, detail=f"PancingItem dengan ID {item_id} tidak ditemukan.")
        return item

    def get_all_items(self, skip: int = 0, limit: int = 100) -> list[PancingItem]:
        """
        Mengambil semua item dari repository.
        Bisa ditambahkan logika bisnis lain di sini sebelum memanggil repo jika diperlukan.
        """
        return self.repo.get_all(skip=skip, limit=limit)

    def create_item(self, item: PancingItemCreate) -> PancingItem:
        """
        Membuat item baru.
        Kita dapat menyisipkan validasi khusus (contoh: apakah nama barang dilarang) di fungsi ini
        sebelum data diteruskan ke repository untuk disimpan.
        """
        # Contoh validasi bisnis sederhana:
        if item.name.lower() == "bom ikan":
             raise HTTPException(status_code=400, detail="Penggunaan bom ikan dilarang keras!")
             
        return self.repo.create(item)

    def update_item(self, item_id: int, item_update: PancingItemUpdate) -> PancingItem:
        """
        Mengupdate item yang ada.
        Fungsi ini memanggil fungsi helper get_item_or_404() terlebih dahulu untuk memastikan barangnya ada,
        kemudian meneruskan pembaruan ke layer repository.
        """
        db_item = self.get_item_or_404(item_id)
        return self.repo.update(db_item=db_item, item_update=item_update)

    def delete_item(self, item_id: int) -> None:
        """
        Menghapus item.
        Pastikan itemnya ada dengan get_item_or_404(), lalu kirim perintah delete ke repository.
        """
        db_item = self.get_item_or_404(item_id)
        self.repo.delete(db_item=db_item)
