from pydantic import BaseModel

class CompanyCreate(BaseModel):
    name: str
    location: str | None = None

class CompanyResponse(BaseModel):
    id: int
    name: str
    location: str | None = None

    class Config:
        orm_mode = True
