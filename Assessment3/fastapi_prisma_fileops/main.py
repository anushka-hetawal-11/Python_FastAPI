from fastapi import FastAPI
from app.routes.file_routes import router as file_router
from app.database import connect_db, disconnect_db

app = FastAPI(title="File Handling API with Prisma")

app.include_router(file_router)

@app.on_event("startup")
async def startup():
    await connect_db()

@app.on_event("shutdown")
async def shutdown():
    await disconnect_db()

@app.get("/")
def home():
    return {"message": "File Handling API running successfully!"}
