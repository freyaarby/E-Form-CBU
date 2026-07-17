from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class BAP(Base):
    __tablename__ = "bap"
    id = Column(Integer, primary_key=True, index=True)
    document_no = Column(String(30), unique=True, nullable=False)
    tanggal = Column(Date)
    costumerJob = Column(String(100))
    bap_no = Column(String(100))
    credit_no = Column(String(100))
    bc_no = Column(String(100))
    statusBarang = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)

    items = relationship(
        "BAPItem",
        back_populates="bap",
        cascade="all, delete-orphan"
    )


