from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: float
    companyId: int
    categoryId: int

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    companyId: int
    categoryId: int

    class Config:
        orm_mode = True

