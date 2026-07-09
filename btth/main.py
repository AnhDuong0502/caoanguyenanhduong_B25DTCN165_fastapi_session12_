from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from parking_service import (
    get_all_documents,
    create_document,
    delete_document,
)
from schema import CreateDocument

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    return get_all_documents(db)


@app.post("/documents")
def add_document(
    document: CreateDocument,
    db: Session = Depends(get_db),
):
    return create_document(document, db)


@app.delete("/documents/{document_id}")
def remove_document(
    document_id: int,
    db: Session = Depends(get_db),
):
    return delete_document(document_id, db)
