from fastapi import APIRouter, HTTPException
from app.schemas.product_schema import ProductCreate, ProductResponse
from app.services import product_service

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse)
async def create_product(product: ProductCreate):
    return await product_service.create_product(product)

@router.get("/", response_model=list[ProductResponse])
async def list_products():
    return await product_service.get_all_products()

@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int):
    product = await product_service.get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/search/{keyword}", response_model=list[ProductResponse])
async def search_product(keyword: str):
    return await product_service.search_products(keyword)

@router.delete("/{product_id}")
async def delete_product(product_id: int):
    deleted = await product_service.delete_product(product_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully"}
