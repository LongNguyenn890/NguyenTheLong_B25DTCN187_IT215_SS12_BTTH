from pydantic import BaseModel

class DocumentSchema(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str