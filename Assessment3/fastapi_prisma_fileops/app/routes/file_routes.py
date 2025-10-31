from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from io import StringIO, BytesIO
import csv
import pandas as pd
from app.crud import file_crud
from app.schemas.file_schema import FileRecordCreate

router = APIRouter(prefix="/files", tags=["Files"])

@router.post("/upload-csv/")
async def upload_csv(file: UploadFile = File(...)):
    try:
        content = await file.read()
        decoded = content.decode("utf-8").splitlines()
        reader = csv.DictReader(decoded)
        records = [FileRecordCreate(**row) for row in reader]
        created = await file_crud.create_multiple(records)
        return {"message": f"{len(created)} records uploaded successfully."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/add/")
async def add_record(record: FileRecordCreate):
    try:
        new_record = await file_crud.create_record(record)
        return new_record
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/download/")
async def download_data(limit: int = None, format: str = "csv"):
    records = await file_crud.get_records(limit)
    if not records:
        raise HTTPException(status_code=404, detail="No records found.")

    df = pd.DataFrame([r.dict() for r in records])

    if format == "csv":
        buffer = StringIO()
        df.to_csv(buffer, index=False)
        buffer.seek(0)
        return StreamingResponse(
            buffer, media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=data.csv"}
        )

    elif format in ["xls", "xlsx"]:
        buffer = BytesIO()
        with pd.ExcelWriter(buffer) as writer:
            df.to_excel(writer, index=False)
        buffer.seek(0)
        return StreamingResponse(
            buffer,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": "attachment; filename=data.xlsx"}
        )

    else:
        raise HTTPException(status_code=400, detail="Invalid format. Use csv, xls, or xlsx.")
