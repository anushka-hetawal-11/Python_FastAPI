from fastapi import APIRouter, HTTPException
from app.schemas.company_schema import CompanyCreate, CompanyResponse
from app.services import company_service

router = APIRouter(prefix="/companies", tags=["Companies"])

@router.post("/", response_model=CompanyResponse)
async def create_company(company: CompanyCreate):
    return await company_service.create_company(company)

@router.get("/", response_model=list[CompanyResponse])
async def list_companies():
    return await company_service.get_all_companies()

@router.get("/{company_id}", response_model=CompanyResponse)
async def get_company(company_id: int):
    company = await company_service.get_company_by_id(company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company
