from sqlalchemy import Column, Integer, String
from database import Base

class PancingItem(Base):
    """
    Ini adalah ORM Model.
    Tanggung Jawab: Mendefinisikan struktur tabel 'pancing_items' di dalam database.
    Layer ini HANYA berurusan dengan struktur data statis untuk mapping ke database (SQLAlchemy).
    """
    __tablename__ = "pancing_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    quantity = Column(Integer, default=0)
    size = Column(String, index=True)
