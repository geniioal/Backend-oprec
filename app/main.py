from fastapi import FastAPI
from .database import engine
from . import models
from .routers import users, items

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Backend Oprec API",
    description="RESTful API Manajemen Tugas dengan Autentikasi JWT",
    version="1.0.0"
)

# Menghubungkan router ke aplikasi utama
app.include_router(users.router)
app.include_router(items.router)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Server Backend berhasil berjalan! Kunjungi /docs untuk dokumentasi interaktif."}