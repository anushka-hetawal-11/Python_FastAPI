from app.database import db
from app.schemas.product_schema import ProductCreate

async def create_product(data: ProductCreate):
    return await db.product.create(data=data.dict())

async def get_all_products():
    return await db.product.find_many(include={"company": True, "category": True})

async def get_product_by_id(product_id: int):
    return await db.product.find_unique(where={"id": product_id}, include={"company": True, "category": True})

async def search_products(keyword: str):
    return await db.product.find_many(
        where={
            "OR": [
                {"name": {"contains": keyword, "mode": "insensitive"}},
                {"company": {"name": {"contains": keyword, "mode": "insensitive"}}},
                {"category": {"name": {"contains": keyword, "mode": "insensitive"}}},
            ]
        },
        include={"company": True, "category": True},
    )

async def delete_product(product_id: int):
    return await db.product.delete(where={"id": product_id})
