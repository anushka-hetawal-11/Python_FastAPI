from app.database import db
from app.schemas.category_schema import CategoryCreate

async def create_category(data: CategoryCreate):
    return await db.category.create(data=data.dict())

async def get_all_categories():
    return await db.category.find_many(include={"products": True})

async def get_category_by_id(category_id: int):
    return await db.category.find_unique(where={"id": category_id}, include={"products": True})