from datetime import date
from decimal import Decimal
from typing import List
from pydantic import BaseModel

class GoodReturnItemCreate(BaseModel):
    name: str
    qty: Decimal
    uom: str
    lot: date
    note: str

class GoodReturnCreate(BaseModel):
    company: str
    invoiceNo: str
    outlet: str
    reffNo: str
    date: date
    stbNo: str
    cmNo: str
    generalNote: str

    items: List[GoodReturnItemCreate]


class GoodReturnResponse(BaseModel):
    id: int
    message: str

    class Config:
        from_attributes = True