from fastapi import APIRouter, HTTPException, UploadFile, BackgroundTasks
from fastapi.responses import FileResponse
from schemas.file import FileStatus
from services.file import save_file, get_file, delete_file_by_id, get_files
import os

router = APIRouter()

@router.post("/upload", status_code=201)
async def upload_file(file: UploadFile, background_tasks: BackgroundTasks):    
    background_tasks.add_task(save_file, file)
    return {'file': str(file)}

@router.get("/get_all")
async def get_all_files():
    result = await get_files()    
    return result

@router.get("/download/{file_id}")
async def download_file(file_id: int):
    result = await get_file(file_id)
    
    if result == FileStatus.DATABASE_MISSING:
        raise HTTPException(status_code=404, detail="File not found")
    
    if result == FileStatus.PHYSICAL_MISSING:
        raise HTTPException(status_code=404, detail="Physical file missing")
        
    return FileResponse(
        path=result.path,        
        filename="result.txt",        
        media_type='application/octet-stream'
    ) # Возвращаю сам файл

@router.delete("/delete/{file_id}")
async def delete_file(file_id: int):
    file_from_db = await delete_file_by_id(file_id)
    return {"message": f"deleted file with id: {file_from_db.id}"}