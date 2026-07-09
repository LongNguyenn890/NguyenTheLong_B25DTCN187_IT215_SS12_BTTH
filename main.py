from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

from model import DocumentModel
from database import engine, Base, get_db
from schema import DocumentSchema
import UserService

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/documents")
def get_all_documents(db: Session = Depends(get_db)):
    return {
        "message": "Danh sách tài liệu",
        "data": UserService.get_all(db)
    }


@app.post("/documents")
def add_document(document: DocumentSchema, db: Session = Depends(get_db)):

    new_document = UserService.add_document(db, document)

    return {
        "message": "Thêm tài liệu mới thành công",
        "data": new_document
    }


@app.delete("/documents/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):

    document = UserService.delete_document(document_id, db)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy tài liệu"
        )
    
    return {
        "message": "Xóa tài liệu thành công",
        "data": document
    }