from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.data.db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def home():
    return {"status": "FastAPI + MySQL funcionando"}
