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


class GoodReturn(Base):
    __tablename__ = "good_return"
    id = Column(Integer, primary_key=True, index=True)
    document_no = Column(String(30), unique=True, nullable=False)
    company = Column(String(100))
    invoice_no = Column(String(100))
    outlet = Column(String(100))
    reff_no = Column(String(100))
    stb_no = Column(String(100))
    cm_no = Column(String(100))
    date = Column(Date)
    general_note = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    items = relationship(
        "GoodReturnItem",
        back_populates="good_return",
        cascade="all, delete-orphan"
    )