# Task Management RESTful API (Oprec Backend 2026)

RESTful API sederhana untuk mengelola daftar tugas (To-Do List) menggunakan **Python (FastAPI)** dan **PostgreSQL**, dilengkapi fitur registrasi, login JWT, dan keamanan database.

## Fitur Utama
* **Register & Login:** Password dienkripsi menggunakan `bcrypt` dan autentikasi menggunakan **JWT (JSON Web Token)**.
* **Keamanan:** Menggunakan SQLAlchemy ORM untuk mencegah serangan SQL Injection.
* **CRUD Tugas:** Pengguna dapat membuat, melihat, mengubah, dan menghapus tugas miliknya sendiri.

## Cara Menjalankan di Komputer Lokal
1. Buat virtual environment: `python -m venv venv`
2. Aktifkan virtual environment: `venv\Scripts\activate` (Windows)
3. Instal semua kebutuhan: `pip install -r requirements.txt`
4. Buat file `.env` berisi `DATABASE_URL`, `SECRET_KEY`, `ALGORITHM`, dan `ACCESS_TOKEN_EXPIRE_MINUTES`.
5. Jalankan server: `uvicorn app.main:app --reload`

## Dokumentasi API (Hasil Uji Postman)

### 1. Register Akun Baru
* **Endpoint:** `POST /register`
* **Body (JSON):**
  ```json
  {
    "username": "genio123",
    "password": "passwordaman"
  }