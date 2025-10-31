from pydantic import BaseModel

class FileRecordCreate(BaseModel):
    name: str
    email: str
    age: int

class FileRecordResponse(FileRecordCreate):
    id: int
    class Config:
        from_attributes = True
