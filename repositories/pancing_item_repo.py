from sqlalchemy.orm import Session
from models.pancing_item import PancingItem
from schemas.pancing_item import PancingItemCreate, PancingItemUpdate
from typing import Optional

# -- LAYER REPOSITORY --
# Tanggung Jawab: Menyediakan abstraksi untuk semua operasi database (CRUD murni).
# Layer ini tidak boleh tahu menahu tentang HTTP Requests, FastAPI Depends, atau logika bisnis yang rumit.
# Tujuan utamanya adalah melakukan query ke SQLAlchemy.

class PancingItemRepository:
    def __init__(self, session: Session):
        """
        Constructor repository.
        Menerima session database SQLAlchemy untuk melakukan eksekusi query.
        """
        self.session = session

    def get_by_id(self, item_id: int) -> Optional[PancingItem]:
        """
        Mengambil satu record PancingItem berdasarkan ID.
        Mengembalikan object PancingItem jika ditemukan, atau None jika tidak.
        """
        return self.session.query(PancingItem).filter(PancingItem.id == item_id).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> list[PancingItem]:
        """
        Mengambil daftar PancingItem dengan dukungan pagination sederhana (skip & limit).
        """
        return self.session.query(PancingItem).offset(skip).limit(limit).all()

    def create(self, item: PancingItemCreate) -> PancingItem:
        """
        Membuat record PancingItem baru di database.
        Menerima schema Pydantic, mengubahnya menjadi model ORM, lalu menyimpannya ke database.
        """
        # Konversi Pydantic Schema menjadi SQLAlchemy Model
        db_item = PancingItem(**item.model_dump())
        self.session.add(db_item)
        self.session.commit()
        self.session.refresh(db_item) # Refresh agar ID tergenerate ditarik dari DB
        return db_item

    def update(self, db_item: PancingItem, item_update: PancingItemUpdate) -> PancingItem:
        """
        Memperbarui record PancingItem yang sudah ada di database.
        Menerima object PancingItem asli yang diambil dari database, dan schema update.
        """
        update_data = item_update.model_dump(exclude_unset=True) # Hanya ambil nilai yang dikirimkan client
        
        for key, value in update_data.items():
            setattr(db_item, key, value) # Update property pada ORM object
            
        self.session.commit()
        self.session.refresh(db_item)
        return db_item

    def delete(self, db_item: PancingItem) -> None:
        """
        Menghapus record PancingItem dari database.
        """
        self.session.delete(db_item)
        self.session.commit()
