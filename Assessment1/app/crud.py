from sqlalchemy.orm import Session, joinedload #(like fetch EAGER type)
from sqlalchemy import or_, cast, String
from fastapi import HTTPException
from app import models, schemas



def create_company(db: Session, company: schemas.CompanyCreate):
    existing_company = db.query(models.Company).filter(
        models.Company.name == company.name
    ).first()
    if existing_company:
        raise HTTPException(status_code=400, detail="Company with this name already exists")

    new_company = models.Company(**company.dict())
    db.add(new_company)
    db.commit()
    db.refresh(new_company)   #update obj with auto assign id
    return new_company

def get_companies(db: Session):
    return db.query(models.Company).all()



def create_category(db: Session, category: schemas.CategoryCreate):
    existing_category = db.query(models.Category).filter(
        models.Category.name == category.name
    ).first()
    if existing_category:
        raise HTTPException(status_code=400, detail="Category with this name already exists")

    new_category = models.Category(**category.dict())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

def get_categories(db: Session):
    return db.query(models.Category).all()



#also save company n category 
def create_product(db: Session, product: schemas.ProductCreate):
    existing_product = db.query(models.Product).filter(
        models.Product.name == product.name,
        models.Product.company_id == product.company_id     #bc because diff companies can have products with same name
    ).first()
    if existing_product:
        raise HTTPException(status_code=400, detail="Product with this name already exists for this company")

    new_product = models.Product(**product.dict())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product     


def get_products(db: Session):
    return db.query(models.Product).options(
        joinedload(models.Product.company),
        joinedload(models.Product.category)
    ).all()    #due to bidirectional rel it will fetch company n category too


def get_product_by_id(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()


def delete_product(db: Session, product_id: int):
    product = get_product_by_id(db, product_id)
    if product:
        db.delete(product)
        db.commit()
        return True
    return False


def search_products(db: Session, query: str = "", company_id: int = None):
    q = db.query(models.Product).options(
        joinedload(models.Product.company),
        joinedload(models.Product.category)
    )

    q = q.join(models.Category)

    if query:
        q = q.filter(
            or_(
                models.Product.name.ilike(f"%{query}%"),        # ilike is case-insensitive SQL LIKE
                models.Category.name.ilike(f"%{query}%"),        #or_ logical OR
                cast(models.Product.price, String).ilike(f"%{query}%")  #cast se converting numeric price to string for better search
            )
        )   

    if company_id:
        q = q.filter(models.Product.company_id == company_id)

    return q.all() 