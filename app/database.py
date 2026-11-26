import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Memuat isi file .env
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Membuat mesin penghubung ke database
engine = create_engine(DATABASE_URL)

# Membuat sesi untuk setiap transaksi data (tambah/ubah/hapus)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cetakan dasar untuk membuat tabel database
Base = declarative_base()

# Fungsi bantuan agar setiap request mendapat koneksi database lalu menutupnya kembali
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()