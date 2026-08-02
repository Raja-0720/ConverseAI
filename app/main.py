from fastapi import FastAPI

from app.api.routes import router
from app.services.rag_service import rag_service

from app.database.db import init_db

init_db()

app = FastAPI(
    title="ConverseAI API",
    version="1.0.0",
)

app.include_router(router)


@app.on_event("startup")
def startup():
    rag_service.load_document("sample.pdf")
    print("✅ PDF Loaded")


@app.get("/")
def root():
    return {
        "message": "ConverseAI API is Running 🚀"
    }