from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Text
from sqlalchemy import ForeignKey
from sqlalchemy import Date
from sqlalchemy.orm import relationship

from app.database import Base

class BAPItem(Base):
    __tablename__ = "bap_item"
    id = Column(Integer, primary_key=True)

    bap_id = Column(
        Integer,
        ForeignKey("bap.id")
    )

    item_code = Column(String(255))
    nama_barang = Column(String(255))
    lot_no = Column(Date)
    qty = Column(Float)
    uom = Column(String(50))
    lokasi = Column(String(255))
    keterangan = Column(Text)
    bap = relationship(
        "BAP",
        back_populates="items"
    )