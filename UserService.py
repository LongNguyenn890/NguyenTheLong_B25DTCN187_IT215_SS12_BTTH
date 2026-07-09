from sqlalchemy.orm import Session

from model import DocumentModel
from schema import DocumentSchema


def get_all(db: Session):
    return db.query(DocumentModel).all()


def add_document(db: Session, document: DocumentSchema):

    new_document = DocumentModel(
        title = document.title,
        subject = document.subject,
        document_type = document.document_type,
        file_url = document.file_url
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)


    return new_document


def delete_document(id: int, db: Session):

    current_document = db.query(DocumentModel).filter(id == DocumentModel.id).first()

    if not current_document:
        return None
    

    db.delete(current_document)
    db.commit()

    return current_document