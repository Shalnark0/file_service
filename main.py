from fastapi import FastAPI
from api.routes import file

app = FastAPI()

app.include_router(file.router, prefix="/file")