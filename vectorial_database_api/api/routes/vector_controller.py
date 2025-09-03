from fastapi import APIRouter, UploadFile, HTTPException

router = APIRouter()

@router.post("/generate-vectorial-database")
async def generate_vectorial_database(file: UploadFile):
    allowed_types = [
        "text/csv",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ]

    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Wrong file content_type!")

    content = await file.read()

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(content),
    }
