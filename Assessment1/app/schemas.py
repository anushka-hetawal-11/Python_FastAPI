from pydantic import BaseModel
from typing import Optional


class CategoryBase(BaseModel):
    name: str


class CategoryCreate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int

    class Config:
        from_attributes = True  



class CompanyBase(BaseModel):
    name: str
    location: Optional[str] = None 


class CompanyCreate(CompanyBase):
    pass


class CompanyResponse(CompanyBase):
    id: int

    class Config:
        from_attributes = True



class ProductBase(BaseModel):
    name: str
    price: float
    company_id: int
    category_id: int


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int
    company: Optional[CompanyResponse]
    category: Optional[CategoryResponse]

    class Config:
        from_attributes = True
