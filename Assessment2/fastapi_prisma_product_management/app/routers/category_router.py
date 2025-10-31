from fastapi import APIRouter, HTTPException
from app.schemas.category_schema import CategoryCreate, CategoryResponse
from app.services import category_service

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=CategoryResponse)
async def create_category(category: CategoryCreate):
    return await category_service.create_category(category)

@router.get("/", response_model=list[CategoryResponse])
async def list_categories():
    return await category_service.get_all_categories()

@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(category_id: int):
    category = await category_service.get_category_by_id(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category
