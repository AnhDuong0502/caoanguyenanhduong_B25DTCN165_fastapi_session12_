from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from model import Documents
from schema import CreateDocument


def get_all_documents(db: Session):
    return db.query(Documents).all()


def create_document(document: CreateDocument, db: Session):
    new_document = Documents(**document.model_dump())

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return new_document


def delete_document(document_id: int, db: Session):
    document = db.query(Documents).filter(Documents.id == document_id).first()

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy tài liệu"
        )

    db.delete(document)
    db.commit()

    return {"message": "Xóa tài liệu thành công"}
