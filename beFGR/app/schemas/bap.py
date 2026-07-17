from datetime import date
from decimal import Decimal
from typing import List
from pydantic import BaseModel

class BAPItemCreate(BaseModel):
    itemCode: str
    namaBarang: str
    lotNo: date
    qty: Decimal
    uom: str
    lokasi: str
    keterangan: str

class BAPCreate(BaseModel):
    tanggal: date
    costumerJob: str
    bapNo: str
    creditNo: str
    bcNo: str
    statusBarang: str

    items: List[BAPItemCreate]


class BAPResponse(BaseModel):
    id: int
    message: str

    class Config:
        from_attributes = True