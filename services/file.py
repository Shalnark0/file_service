from db.base import AsyncSessionLocal
from db.models import File
import shutil
from pathlib import Path
from db.base import init_models
from sqlalchemy import select
import os
from schemas.file import FileStatus
import asyncio

async def save_file(file):     
      
    await init_models() # создание таблиц в бд
 
    upload_folder = Path("uploads")

    upload_folder.mkdir(exist_ok=True)

    file_path = upload_folder / file.filename

    with file_path.open('wb') as buffer:
        shutil.copyfileobj(file.file, buffer)

    async with AsyncSessionLocal() as session:
        new_file = File(path=str(file_path))

        print(new_file.path)

        session.add(new_file)
        
        await session.commit()


async def get_file(file_id: int):
    async with AsyncSessionLocal() as session:
        
        file_metadata = await session.get(File, file_id)     #   Получение метаданных файла из базы данных     
        
        if not file_metadata:
            return FileStatus.DATABASE_MISSING
        
        if not os.path.exists(file_metadata.path):
            print(file_metadata.path)
            return FileStatus.PHYSICAL_MISSING
        
        print(f"Найден файл: {file_metadata.id}")

    return file_metadata

async def get_files():
    async with AsyncSessionLocal() as session:
        
        stmt = select(File)
        
        result = await session.scalars(stmt)

        files = result.all()

        return files

async def delete_file_by_id(id: int):
    async with AsyncSessionLocal() as session:
      
        file = await session.get(File, id)
        
        await asyncio.to_thread(os.remove, file.path)
                
        await session.delete(file)
        await session.commit()
        
    return file