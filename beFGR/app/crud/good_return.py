from sqlalchemy.orm import Session

from app.models.good_return import GoodReturn
from app.models.good_return_item import GoodReturnItem


def generate_document_no(db):
    last = (
        db.query(GoodReturn)
        .order_by(GoodReturn.id.desc())
        .first()
    )

    if not last:
        return "FRM/SSG.AC/010/001"

    last_number = int(last.document_no.split("/")[-1])
    new_number = last_number + 1

    return f"FRM/SSG.AC/010/{new_number:03d}"


def create_good_return(db: Session, data):

    doc = generate_document_no(db)

    print("==========================")
    print("DOCUMENT NO =", doc)
    print("==========================")

    header = GoodReturn(
        document_no=doc,
        company=data.company,
        invoice_no=data.invoiceNo,
        outlet=data.outlet,
        reff_no=data.reffNo,
        date=data.date,
        stb_no=data.stbNo,
        cm_no=data.cmNo,
        general_note=data.generalNote
    )

    print("HEADER DOCUMENT =", header.document_no)

    db.add(header)
    db.commit()
    db.refresh(header)

    for item in data.items:

        detail = GoodReturnItem(
            good_return_id=header.id,
            item_name=item.name,
            qty=item.qty,
            uom=item.uom,
            lot_no=item.lot,
            note=item.note
        )

        db.add(detail)

    db.commit()

    return header

