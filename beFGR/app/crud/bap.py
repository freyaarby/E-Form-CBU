from sqlalchemy.orm import Session
from app.models.bap import BAP
from app.models.bap_item import BAPItem

def generate_document_no(db):
    last = (
        db.query(BAP)
        .order_by(BAP.id.desc())
        .first()
    )

    if not last:
        return "FRM/SSG.AC/008/001"

    last_number = int(last.document_no.split("/")[-1])
    new_number = last_number + 1

    return f"FRM/SSG.AC/008/{new_number:03d}"


def create_bap(db: Session, data):

    doc = generate_document_no(db)

    print("==========================")
    print("DOCUMENT NO =", doc)
    print("==========================")

    header = BAP(
        document_no = doc, 
        tanggal = data.tanggal,
        costumerJob = data.costumerJob,
        bap_no = data.bapNo,
        credit_no = data.creditNo,
        bc_no = data.bcNo,
        statusBarang = data.statusBarang
    )

    print("HEADER DOCUMENT =", header.document_no)

    db.add(header)
    db.commit()
    db.refresh(header)

    for item in data.items:

        detail = BAPItem(
            bap_id=header.id,
            # item code?
            nama_barang=item.name,
            lot_no=item.lot,
            qty=item.qty,
            uom=item.uom,
            lokasi=item.lokasi,
            keterangan=item.keterangan
        )

        db.add(detail)

    db.commit()

    return header

