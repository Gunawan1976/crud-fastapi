# Belajar FastAPI dengan Clean / Layered Architecture

Proyek ini adalah contoh aplikasi API (CRUD) sederhana untuk mengelola entitas `PancingItem`. Proyek ini dirancang secara khusus sebagai bahan edukasi tentang bagaimana cara menyusun aplikasi FastAPI yang terstruktur dan scalable (menggunakan pola *Clean / Layered Architecture*).

## Struktur Layer & Alur Data (Data Flow)

Dalam arsitektur *Clean/Layered*, kita membagi tanggung jawab setiap file menjadi beberapa lapisan yang jelas.

### Alur Request -> Response
Jika seorang client (misalnya aplikasi React atau Postman) mengirim `POST /pancing-items`, inilah yang terjadi:

1. **Router (`routers/pancing_item_router.py`)**:
   - Router mendengarkan request HTTP di alamat `/pancing-items`.
   - Router menggunakan `Depends(get_db)` dari `database.py` untuk membuka sesi (koneksi) dengan database.
   - Pydantic memvalidasi format data dari client melalui file schema.
   - Router memanggil fungsi di layer **Service**.
2. **Service (`services/pancing_item_service.py`)**:
   - Service menerima data dari Router. Di sinilah **logika bisnis** berada. (Contoh: Mengecek stok gudang, menolak nama barang terlarang).
   - Setelah logika bisnis divalidasi dengan aman, Service akan memanggil fungsi di layer **Repository**.
3. **Repository (`repositories/pancing_item_repo.py`)**:
   - Repository adalah layer paling bawah yang "mengotori tangannya" dengan database. Layer ini menggunakan SQLAlchemy untuk menjalankan query (`INSERT INTO ...`).
   - Repository mengembalikan data Model (ORM) ke layer Service.
4. **Service (Kembali)**:
   - Service meneruskan data yang dikembalikan repository kembali ke atas menuju Router.
5. **Router (Kembali)**:
   - Router mengambil data Model (ORM) tersebut.
   - Pydantic secara otomatis mengubah (serialize) data ORM menjadi JSON yang sesuai dengan Schema Response (`PancingItemResponse`).
   - Router mengirim Response (JSON) kepada Client.

### Konsep Dependency Injection (`Depends`)
Di FastAPI, `Depends` adalah sistem yang luar biasa keren untuk *Dependency Injection* (DI).
Alih-alih membuat koneksi database (`db = SessionLocal()`) berulang-ulang di setiap baris dan pusing mencari cara menutup koneksinya (`db.close()`), kita mendelegasikan tugas tersebut kepada `Depends`.

Contoh di aplikasi ini:
1. File `database.py` punya fungsi `get_db()`. Menggunakan `yield` menjamin koneksi database dibuka sebelum request, dan ditutup (`finally: db.close()`) setelah request selesai, baik requestnya error maupun berhasil!
2. Di file `routers/pancing_item_router.py`, kita membuat fungsi `get_pancing_service` yang bergantung pada `Depends(get_db)`.
3. Pada setiap fungsi endpoint, kita tambahkan `service: PancingItemService = Depends(get_pancing_service)`.

Hasilnya: FastAPI secara otomatis membangun dan menyuntikkan class Service (yang sudah terhubung ke database) ke endpoint Anda tanpa perlu Anda pusing melakukan instansiasi berulang kali!

---

## Langkah-langkah Install dan Menjalankan Aplikasi

Berikut adalah cara menjalankan aplikasi ini secara lokal di komputer Anda:

### 1. Buka Terminal
Pastikan Anda berada di dalam folder root aplikasi ini (tempat file `main.py` berada).
```bash
cd "/Users/ari/Library/Mobile Documents/com~apple~CloudDocs/crud-fastapi"
```

### 2. Buat Virtual Environment (Sangat Disarankan)
Virtual environment (venv) akan mengisolasi instalasi dependensi Anda agar tidak bentrok dengan proyek Python lain.
```bash
python3 -m venv venv
```

### 3. Aktifkan Virtual Environment
Aktifkan `venv` menggunakan perintah berikut (Khusus macOS / Linux):
```bash
source venv/bin/activate
```
*(Anda akan melihat teks `(venv)` muncul di sebelah kiri pada terminal Anda).*

### 4. Install Dependensi
Jalankan perintah ini untuk mengunduh semua modul (FastAPI, SQLAlchemy, dll) yang kita butuhkan dari `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 5. Jalankan Server Aplikasi
Kita menggunakan Uvicorn, yaitu server asynchronous cepat untuk menjalankan FastAPI:
```bash
uvicorn main:app --reload
```
*Catatan: Jika port 8000 sudah terpakai (error "Address already in use"), Anda bisa menggunakan port lain, misalnya 8080: `uvicorn main:app --reload --port 8080`*

Penjelasan `main:app` -> `main` adalah nama file kita (`main.py`) dan `app` adalah nama variabel dari `app = FastAPI()` di dalamnya. Flag `--reload` membuat server merestart otomatis saat ada file yang diubah.

### 6. Coba Akses!
- Buka browser dan pergi ke: http://localhost:8000 (Atau 8080 jika Anda mengganti portnya)
- Buka **Swagger UI**: http://localhost:8000/docs (Ini adalah tempat bermain! Anda dapat menguji Create, Read, Update, Delete secara langsung dari browser Anda!)

### 7. Cara Memberhentikan Aplikasi
Untuk mematikan (stop) server FastAPI yang sedang berjalan, pastikan aplikasi terminal/command prompt Anda sedang aktif di layar yang menjalankan server tersebut, lalu tekan kombinasi *keyboard*:
**`CTRL + C`**
Server akan segera mati secara aman.
