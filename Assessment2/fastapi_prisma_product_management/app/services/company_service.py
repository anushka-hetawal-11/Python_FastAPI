from app.database import db
from app.schemas.company_schema import CompanyCreate

async def create_company(data: CompanyCreate):
    return await db.company.create(data=data.dict())

async def get_all_companies():
    return await db.company.find_many(include={"products": True})

async def get_company_by_id(company_id: int):
    return await db.company.find_unique(where={"id": company_id}, include={"products": True})
