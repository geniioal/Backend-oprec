# Task Management RESTful API (Oprec Backend 2026)

RESTful API sederhana untuk mengelola daftar tugas (To-Do List) menggunakan **Python (FastAPI)** dan **PostgreSQL**, dilengkapi fitur registrasi, login JWT, dan keamanan database.

## Fitur Utama
* **Register & Login:** Password dienkripsi menggunakan `bcrypt` dan autentikasi menggunakan **JWT (JSON Web Token)**.
* **Keamanan:** Menggunakan SQLAlchemy ORM untuk mencegah serangan SQL Injection serta pembatasan akses data berdasarkan kepemilikan akun.
* **CRUD Tugas:** Pengguna dapat membuat, melihat, mengubah, dan menghapus tugas miliknya sendiri.

## Teknologi yang Digunakan
* **Backend Framework:** Python, FastAPI, Uvicorn
* **Database & ORM:** PostgreSQL, SQLAlchemy
* **Security:** PyJWT, Passlib (`bcrypt`)

## Cara Menjalankan di Komputer Lokal
1. **Clone repository ini dan masuk ke folder proyek:**
   ```bash
   git clone https://github.com/geniioal/Backend-oprec.git
   cd Backend-oprec
   ```

2. **Buat dan aktifkan *virtual environment*:**
   ```bash
   python -m venv venv

   # Windows:
   venv\Scripts\activate

   # Mac/Linux:
   source venv/bin/activate
   ```

3. **Instal seluruh *library* yang dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Buat file `.env` di folder utama proyek dan isi dengan format berikut:**
   ```env
   DATABASE_URL=postgresql+psycopg://user:password@host/nama_database
   SECRET_KEY=isi_dengan_kode_rahasia_bebas
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. **Jalankan server:**
   ```bash
   uvicorn app.main:app --reload
   ```

## Dokumentasi API (Hasil Uji Postman)

### 1. Register Akun Baru
* **Endpoint:** `POST /register`
* **Body (JSON):**
  ```json
  {
    "username": "genio123",
    "password": "passwordaman"
  }
* **Response (201 Created):**
  ```json
  {
  "id": 1,
  "username": "genio123"
  }

### 2. Login Pengguna
* **Endpoint:** `POST /login`
* **Body (x-www-form-urlencoded):**
  ```json
  {
    "username": "genio123",
    "password": "passwordaman"
  }
* **Response (200 Ok):** 
  ```json
  {
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
  }

### 3. Manajemen Tugas (Wajib menyertakan Header Authorization: Bearer <access_token>)  
| Method | Endpoint | Deskripsi |
| :--- | :--- | :--- |
| `POST` | `/items/` | Menambah tugas baru |
| `GET` | `/items/` | Melihat semua tugas milik pengguna |
| `GET` | `/items/{item_id}` | Melihat detail 1 tugas berdasarkan ID |
| `PUT` | `/items/{item_id}` | Memperbarui data tugas berdasarkan ID |
| `DELETE` | `/items/{item_id}` | Menghapus tugas berdasarkan ID |

* **Contoh Request POST /items/ (JSON):**
  ```json
  {
  "title": "Belajar RESTful API",
  "description": "Menyelesaikan tugas oprec divisi backend",
  "is_completed": false
  }
* **Contoh Response 201 Created :**
  ```json
  {
  "title": "Belajar RESTful API",
  "description": "Menyelesaikan tugas oprec divisi backend",
  "is_completed": false,
  "id": 1,
  "owner_id": 1
  }