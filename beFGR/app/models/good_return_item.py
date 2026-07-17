from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Text
from sqlalchemy import ForeignKey
from sqlalchemy import Date
from sqlalchemy.orm import relationship

from app.database import Base

class GoodReturnItem(Base):
    __tablename__ = "good_return_item"
    id = Column(Integer, primary_key=True)

    good_return_id = Column(
        Integer,
        ForeignKey("good_return.id")
    )

    item_name = Column(String(255))
    qty = Column(Float)
    uom = Column(String(50))
    lot_no = Column(Date)
    note = Column(Text)
    good_return = relationship(
        "GoodReturn",
        back_populates="items"
    )