from app.database import db
from app.schemas.file_schema import FileRecordCreate

async def create_record(data: FileRecordCreate):
    return await db.filerecord.create(data=data.model_dump())

async def create_multiple(records: list[FileRecordCreate]):
    created = []
    for record in records:
        new_rec = await db.filerecord.create(data=record.model_dump())
        created.append(new_rec)
    return created

async def get_records(limit: int = None):
    return await db.filerecord.find_many(take=limit)
