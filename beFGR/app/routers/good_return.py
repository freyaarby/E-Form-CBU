from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.good_return import (
    GoodReturnCreate,
    GoodReturnResponse
)

from app.crud.good_return import generate_document_no
from app.crud.good_return import create_good_return

router = APIRouter(
    prefix="/good-return",
    tags=["Good Return"]
)


@router.post(
    "",
    response_model=GoodReturnResponse
)
def create(
    request: GoodReturnCreate,
    db: Session = Depends(get_db)
):

    header = create_good_return(db, request)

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