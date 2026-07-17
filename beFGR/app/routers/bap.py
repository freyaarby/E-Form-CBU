from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.bap import (
    BAPCreate,
    BAPResponse
)

from app.crud.bap import generate_document_no
from app.crud.bap import create_bap

router = APIRouter(
    prefix="/form-bap",
    tags=["Form BAP"]
)


@router.post(
    "",
    response_model=BAPResponse
)
def create(
    request: BAPCreate,
    db: Session = Depends(get_db)
):

    header = create_bap(db, request)

    return {
    "id": header.id,
    "documentNo": header.document_no,
    "message": "Success"
}

@router.get("/next-number")
def get_next_number(db: Session = Depends(get_db)):

    return {
        "documentNo": generate_document_no(db)
    }