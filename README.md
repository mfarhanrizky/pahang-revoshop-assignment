# REVOSHOP – DATABASE DESIGN & BACKEND API

## Checkpoint 1 – Database Design

### PostgreSQL Installation and Verification

PostgreSQL 19.0 telah berhasil diinstal secara lokal. Kata sandi superuser `postgres` sudah dikonfigurasi, dan instalasi sudah diverifikasi melalui koneksi yang berhasil ke server lokal pada port `1111`.

Untuk proses pengerjaan dan pengelolaan database, digunakan **Visual Studio Code (VS Code)** dengan ekstensi **PostgreSQL**.

**1. PostgreSQL Version**

![PostgreSQL Version](/docs/checkpoint-1/PostgreSQL%20Version.png)

**2. Superuser and Password Configuration Connection Verification**

```bash
psql -U postgres -h localhost -p 1111 -d postgres -W -c "SELECT version(); SELECT current_user, current_database(), inet_server_addr(), inet_server_port();"
```

![Superuser and Password](/docs/checkpoint-1/Superuser%20%26%20Password.png)

**3. Database List & ERD DB (VS Code PostgreSQL Extension)**

![Database List & ERD DB](/docs/checkpoint-1/Database%20List%20%26%20ERD%20DB.png)

Verifikasi tersebut memastikan bahwa PostgreSQL berjalan dengan baik menggunakan pengguna `postgres` pada port `1111`, serta lingkungan kerja di VS Code dengan ekstensi PostgreSQL sudah terhubung dan siap digunakan.

### Struktur Tabel Database

Database REVOSHOP terdiri dari lima tabel utama:

- `users` – Menyimpan informasi akun pengguna.
- `categories` – Menyimpan informasi kategori produk.
- `products` – Menyimpan informasi produk dan memiliki relasi *many-to-one* dengan tabel `categories`.
- `orders` – Menyimpan informasi pesanan yang dibuat oleh pengguna.
- `order_items` – Merupakan tabel penghubung (*junction table*) antara tabel `orders` dan `products`, yang merepresentasikan relasi *many-to-many*. Tabel ini juga menyimpan detail setiap produk dalam pesanan, seperti jumlah dan harga.

### Tabel Users

| Field | TYPE | CONSTRAINTS | DEFAULT |
|---|---|---|---|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `name` | `VARCHAR(150)` | `NOT NULL` | - |
| `email` | `VARCHAR(255)` | `NOT NULL, UNIQUE` | - |
| `password_hash` | `TEXT` | `NOT NULL` | - |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |
| `role` | `VARCHAR(20)` | `NOT NULL` | `'customer'` |

### Tabel Categories

| Field | TYPE | CONSTRAINTS | DEFAULT |
|---|---|---|---|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `name` | `VARCHAR(150)` | `NOT NULL, UNIQUE` | - |
| `description` | `TEXT` | - | `NULL` |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |

### Tabel Products

| Field | TYPE | CONSTRAINTS | DEFAULT |
|---|---|---|---|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `category_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES categories(id), ON UPDATE CASCADE, ON DELETE RESTRICT` | - |
| `name` | `VARCHAR(150)` | `NOT NULL` | - |
| `description` | `TEXT` | - | `NULL` |
| `price` | `NUMERIC(12,2)` | `NOT NULL, CHECK (price >= 0)` | - |
| `stock` | `INT` | `NOT NULL, CHECK (stock >= 0)` | `0` |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |

### Tabel Orders

| Field | TYPE | CONSTRAINTS | DEFAULT |
|---|---|---|---|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `user_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES users(id), ON UPDATE CASCADE, ON DELETE RESTRICT` | - |
| `total_price` | `NUMERIC(12,2)` | `NOT NULL, CHECK (total_price >= 0)` | - |
| `status` | `VARCHAR(20)` | `NOT NULL, CHECK (status IN ('pending', 'processing', 'shipped', 'delivered', 'cancelled'))` | `'pending'` |
| `ordered_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |

### Tabel Order Items

| Field | TYPE | CONSTRAINTS | DEFAULT |
|---|---|---|---|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `order_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES orders(id), ON UPDATE CASCADE, ON DELETE CASCADE` | - |
| `product_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES products(id), ON UPDATE CASCADE, ON DELETE RESTRICT` | - |
| `quantity` | `INT` | `NOT NULL, CHECK (quantity > 0)` | - |
| `unit_price` | `NUMERIC(12,2)` | `NOT NULL, CHECK (unit_price >= 0)` | - |

**Additional Constraint**

| Constraint |
|---|
| `UNIQUE (order_id, product_id)` |

Constraint ini memastikan bahwa produk yang sama tidak tercatat lebih dari satu kali dalam pesanan yang sama.

**Catatan Referential Actions:**

- `CASCADE` pada `ON UPDATE` memastikan perubahan nilai primary key diteruskan ke foreign key yang terkait.
- `CASCADE` pada `ON DELETE` menghapus data anak secara otomatis ketika data induk dihapus.
- `RESTRICT` mencegah penghapusan data induk selama masih terdapat data anak yang merujuk kepadanya.
- Penghapusan data anak tidak akan menyebabkan data induk ikut terhapus.

**Penerapan pada Database REVOSHOP**

| Relasi | ON UPDATE | ON DELETE |
|---|---|---|
| products → categories | CASCADE | RESTRICT |
| orders → users | CASCADE | RESTRICT |
| order_items → orders | CASCADE | CASCADE |
| order_items → products | CASCADE | RESTRICT |

### Alur Pembuatan Tabel

```text
users & categories
       ↓
orders & products
       ↓
   order_items
```

## Seed Data

Seed data digunakan untuk mengisi database REVOSHOP dengan data awal yang realistis dan bervariasi. Data ini bertujuan untuk keperluan pengembangan, pengujian, dan memastikan setiap tabel memiliki data yang saling berhubungan.

### 1. Users

| ID | Name | Email | Password Hash |
|---|---|---|---|
| UUID-USER-001 | Andi Saputra | andi@gmail.com | Hash-Password-001 |
| UUID-USER-002 | Budi Santoso | budi@gmail.com | Hash-Password-002 |
| UUID-USER-003 | Citra Lestari | citra@gmail.com | Hash-Password-003 |
| UUID-USER-004 | Dinda Putri | dinda@gmail.com | Hash-Password-004 |
| UUID-USER-005 | Eko Pratama | eko@gmail.com | Hash-Password-005 |

### 2. Categories

| ID | Name | Description |
|---|---|---|
| UUID-CAT-001 | Electronics | Perangkat elektronik dan gadget |
| UUID-CAT-002 | Fashion | Pakaian dan aksesori |
| UUID-CAT-003 | Home & Living | Perlengkapan rumah tangga |
| UUID-CAT-004 | Sports | Peralatan olahraga |
| UUID-CAT-005 | Books | Buku dan alat tulis |

### 3. Products

| ID | Category ID | Name | Description | Price (IDR) | Stock |
|---|---|---|---|---:|---:|
| UUID-PROD-001 | UUID-CAT-001 | Wireless Mouse | Mouse nirkabel untuk komputer | 150000 | 25 |
| UUID-PROD-002 | UUID-CAT-001 | Mechanical Keyboard | Keyboard mekanis untuk komputer | 450000 | 10 |
| UUID-PROD-003 | UUID-CAT-001 | USB-C Hub | Hub USB-C dengan beberapa port | 275000 | 15 |
| UUID-PROD-004 | UUID-CAT-002 | Casual T-Shirt | Kaos kasual untuk penggunaan sehari-hari | 85000 | 40 |
| UUID-PROD-005 | UUID-CAT-002 | Running Shoes | Sepatu untuk aktivitas olahraga | 550000 | 12 |
| UUID-PROD-006 | UUID-CAT-002 | Backpack | Tas ransel untuk aktivitas sehari-hari | 220000 | 20 |
| UUID-PROD-007 | UUID-CAT-003 | Desk Lamp | Lampu meja untuk ruang kerja | 175000 | 18 |
| UUID-PROD-008 | UUID-CAT-004 | Water Bottle | Botol minum untuk aktivitas olahraga | 65000 | 30 |
| UUID-PROD-009 | UUID-CAT-004 | Yoga Mat | Matras untuk latihan yoga | 130000 | 14 |
| UUID-PROD-010 | UUID-CAT-005 | Clean Code | Buku tentang praktik pemrograman yang baik | 120000 | 8 |

### 4. Orders

| ID | User ID | Total Price (IDR) | Status |
|---|---|---:|---|
| UUID-ORD-001 | UUID-USER-001 | 600000 | delivered |
| UUID-ORD-002 | UUID-USER-002 | 85000 | pending |
| UUID-ORD-003 | UUID-USER-003 | 550000 | shipped |
| UUID-ORD-004 | UUID-USER-001 | 305000 | processing |
| UUID-ORD-005 | UUID-USER-004 | 495000 | delivered |
| UUID-ORD-006 | UUID-USER-005 | 120000 | cancelled |
| UUID-ORD-007 | UUID-USER-002 | 260000 | pending |

### 5. Order Items

| ID | Order ID | Product ID | Quantity | Unit Price (IDR) |
|---|---|---|---:|---:|
| UUID-ITEM-001 | UUID-ORD-001 | UUID-PROD-002 | 1 | 450000 |
| UUID-ITEM-002 | UUID-ORD-001 | UUID-PROD-001 | 1 | 150000 |
| UUID-ITEM-003 | UUID-ORD-002 | UUID-PROD-004 | 1 | 85000 |
| UUID-ITEM-004 | UUID-ORD-003 | UUID-PROD-005 | 1 | 550000 |
| UUID-ITEM-005 | UUID-ORD-004 | UUID-PROD-007 | 1 | 175000 |
| UUID-ITEM-006 | UUID-ORD-004 | UUID-PROD-008 | 2 | 65000 |
| UUID-ITEM-007 | UUID-ORD-005 | UUID-PROD-006 | 1 | 220000 |
| UUID-ITEM-008 | UUID-ORD-005 | UUID-PROD-003 | 1 | 275000 |
| UUID-ITEM-009 | UUID-ORD-006 | UUID-PROD-010 | 1 | 120000 |
| UUID-ITEM-010 | UUID-ORD-007 | UUID-PROD-009 | 1 | 130000 |
| UUID-ITEM-011 | UUID-ORD-007 | UUID-PROD-007 | 1 | 130000 |

### Alur seed.sql

1. users
2. categories
3. products
4. orders
5. order_items

### Catatan Seed Data

- ID pada tabel seed di README merupakan placeholder UUID. Pada `seed.sql`, ID yang tidak dicantumkan dibuat otomatis, sedangkan UUID foreign key harus sesuai dengan ID pada tabel yang dirujuk.
- `password_hash` harus berisi password yang sudah di-hash, bukan password dalam bentuk teks biasa.
- Kolom `created_at` dan `ordered_at` akan terisi secara otomatis menggunakan nilai default `NOW()`.
- `total_price` merupakan hasil penjumlahan `quantity * unit_price` dari seluruh item dalam satu pesanan.
- `unit_price` menyimpan harga produk pada saat transaksi dilakukan. Nilainya dapat berbeda dari harga produk saat ini apabila terjadi perubahan harga.
- Setiap pesanan dapat memiliki satu atau lebih item produk.
- Status pesanan hanya dapat menggunakan nilai `pending`, `processing`, `shipped`, `delivered`, atau `cancelled`.

---

# Checkpoint 2 – Backend API

## Technology Stack

Backend REVOSHOP dikembangkan menggunakan:

- **Python** – Bahasa pemrograman backend.
- **Flask** – Web framework untuk membangun REST API.
- **Flask-SQLAlchemy** – ORM untuk menghubungkan aplikasi dengan PostgreSQL.
- **Flask-Migrate** – Pengelolaan database schema migration menggunakan Alembic.
- **PostgreSQL** – Relational database management system.
- **Postman** – Pengujian endpoint API.

## Project Structure

Struktur utama project:

```text
REVOSHOP/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── database/
│   │   ├── schema.sql
│   │   ├── seed.sql
│   │   └── queries.sql
│   └── migrations/
│       └── versions/
│           └── 5583e0420799_add_role_column_to_users.py
├── PostgreSQL Version.png
├── Superuser & Password.png
├── Database List & ERD DB.png
├── POST user.png
├── GET users.png
├── GET user by id.png
├── pgadmin4-users.png
└── pgadmin4-order-items.png
```

*Catatan: Struktur di atas merupakan gambaran file utama. Pastikan nama file dan folder disesuaikan dengan isi repository aktual.*

## Backend Configuration

Konfigurasi koneksi database dibaca dari environment variables yang disediakan melalui `backend/.env.example`.

Salin file `.env.example` menjadi `.env` di dalam direktori `backend`, kemudian sesuaikan nilainya dengan konfigurasi PostgreSQL lokal.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Contoh konfigurasi:

```env
DB_USERNAME=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=1111
DB_NAME=revoshop_db
```

File `.env` digunakan untuk menyimpan konfigurasi lokal dan tidak boleh di-commit ke repository.

## Setup and Installation

Pastikan Python dan PostgreSQL sudah terinstal.

**1. Masuk ke direktori backend**

```powershell
cd backend
```

**2. Buat virtual environment**

```powershell
python -m venv venv
```

**3. Aktifkan virtual environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```powershell
pip install -r requirements.txt
```

**5. Konfigurasi environment variables**

Salin `.env.example` menjadi `.env`, kemudian isi konfigurasi koneksi PostgreSQL sesuai lingkungan lokal.

**6. Jalankan database migration**

```powershell
flask --app app db upgrade
```

**7. Jalankan Flask application**

```powershell
python app.py
```

Secara default, aplikasi berjalan pada:

```text
http://127.0.0.1:5000
```

## SQLAlchemy Models

SQLAlchemy digunakan untuk memetakan struktur database ke dalam model Python.

Model yang diimplementasikan:

- `User` – Menyimpan data akun pengguna.
- `Category` – Menyimpan kategori produk.
- `Product` – Menyimpan informasi produk dan relasinya dengan kategori.
- `Order` – Menyimpan data pesanan dan relasinya dengan pengguna.
- `order_items` – Association table yang menghubungkan `Order` dan `Product` melalui relasi many-to-many.

Association table `order_items` dibuat menggunakan `db.Table()` dan menyimpan informasi `quantity` serta `unit_price` untuk setiap produk dalam pesanan.

## Database Migration – User Role

Flask-Migrate digunakan untuk mengelola perubahan struktur database.

Migration yang dibuat:

`5583e0420799_add_role_column_to_users.py`

Migration ini menambahkan kolom `role` pada tabel `users` dengan konfigurasi:

| Property | Value |
|---|---|
| Column | `role` |
| Data Type | `VARCHAR(20)` |
| Nullable | `False` |
| Server Default | `'customer'` |

Migration dijalankan menggunakan:

```powershell
flask --app app db upgrade
```

Kolom `role` ditambahkan tanpa menghapus atau mengubah data pengguna yang sudah tersimpan. Data pengguna lama memperoleh nilai default `customer`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/products` | Menampilkan daftar produk. |
| `GET` | `/products/<product_id>` | Menampilkan detail produk berdasarkan ID. |
| `POST` | `/users` | Mendaftarkan pengguna baru. |
| `GET` | `/users` | Menampilkan seluruh pengguna. |
| `GET` | `/users/<user_id>` | Menampilkan detail pengguna berdasarkan UUID. |

### Product Endpoints

Endpoint Product masih menggunakan hardcoded data yang disimpan dalam aplikasi Flask sebagai implementasi awal.

- `GET /products` mengembalikan daftar produk.
- `GET /products/<product_id>` mengembalikan detail produk berdasarkan ID.
- Jika produk tidak ditemukan, API mengembalikan status `404 Not Found`.

### User Endpoints

Endpoint User sudah terhubung dengan PostgreSQL melalui Flask-SQLAlchemy.

**1. Register User – POST `/users`**

Request body:

```json
{
    "username": "John Doe",
    "email": "john@example.com",
    "password": "securepassword"
}
```

Fitur:

- Memvalidasi field wajib.
- Memeriksa apakah email sudah digunakan.
- Melakukan hashing password menggunakan Werkzeug.
- Menyimpan data pengguna ke tabel `users`.
- Menggunakan role default `customer`.

Response status:

- `201 Created` – Registrasi berhasil.
- `400 Bad Request` – Data wajib tidak lengkap.
- `409 Conflict` – Email sudah terdaftar.

**2. Retrieve All Users – GET `/users`**

Mengembalikan daftar pengguna yang tersimpan dalam database, termasuk:

- ID
- Username
- Email
- Role

Password hash tidak disertakan dalam response.

**3. Retrieve User by ID – GET `/users/<user_id>`**

Mengembalikan informasi pengguna berdasarkan UUID.

Response status:

- `200 OK` – Pengguna ditemukan.
- `404 Not Found` – Pengguna tidak ditemukan.

## Testing and Evidence

Pengujian endpoint dilakukan menggunakan Postman, sedangkan verifikasi struktur dan data database dilakukan melalui pgAdmin.

### Postman API Testing

**1. Register User – POST `/users`**

![POST user](/docs/checkpoint-2/POST%20user.png)

**2. Retrieve All Users – GET `/users`**

![GET users](/docs/checkpoint-2/GET%20users.png)

**3. Retrieve User by ID – GET `/users/<user_id>`**

![GET user by id](/docs/checkpoint-2/GET%20user%20by%20id.png)

### pgAdmin Database Verification

**1. Users Table – Role Column Verification**

Verifikasi dilakukan untuk memastikan kolom `role` sudah berhasil ditambahkan dan data pengguna yang sudah ada tetap tersimpan.

![pgAdmin users](/docs/checkpoint-2/pgadmin4-users.png)

**2. Order Items – Many-to-Many Relationship Verification**

Verifikasi dilakukan untuk memastikan satu pesanan dapat memiliki beberapa produk melalui association table `order_items`.

![pgAdmin order items](/docs/checkpoint-2/pgadmin4-order-items.png)

## Implementation Notes

- User registration dan retrieval menggunakan database PostgreSQL.
- Password disimpan dalam bentuk hash, bukan plaintext.
- Kolom `username` pada API dipetakan ke kolom `name` pada database.
- Role pengguna memiliki default `customer`.
- Product endpoints masih menggunakan hardcoded data dan belum menggunakan operasi database.
- `order_items` merupakan association table untuk relasi many-to-many antara pesanan dan produk.
- Database migration digunakan untuk memperbarui schema tanpa menghapus data pengguna yang sudah ada.
- Implementasi API pada checkpoint ini berfokus pada registrasi dan pengambilan data pengguna, bukan full CRUD untuk seluruh resource.


---

# Checkpoint 3 – Modular Backend API, Authentication, Testing & Load Testing

Checkpoint 3 mengembangkan backend REVOSHOP dari implementasi awal menjadi REST API modular penuh dengan autentikasi JWT, *role-based access control* (RBAC), validasi input dan integritas transaksi PostgreSQL, *unit testing* otomatis menggunakan `pytest`, pengujian manual seluruh endpoint di Postman, verifikasi database di pgAdmin 4, serta simulasi *load testing* 50–200 *virtual users* (VUs).

## Tech Stack

- **Python** – Bahasa pemrograman backend.
- **Flask (`3.1.3`)** – Web framework REST API berbasis *Blueprints*.
- **Flask-SQLAlchemy (`3.1.1`) / SQLAlchemy (`2.1.10`)** – ORM untuk PostgreSQL.
- **Flask-Migrate (`4.1.0`) / Alembic (`1.20.1`)** – Manajemen migrasi skema database.
- **Flask-JWT-Extended (`4.7.4`) / PyJWT (`2.15.1`)** – Autentikasi JSON Web Token (masa aktif 1 jam).
- **Werkzeug (`3.1.9`)** – Hashing dan verifikasi password.
- **psycopg2-binary (`2.9.13`)** – Driver PostgreSQL untuk Python.
- **python-dotenv (`1.2.4`)** – Pemuatan konfigurasi environment dari file `.env`.
- **pytest (`9.2.0`)** – Framework *unit testing* otomatis.
- **PostgreSQL 19.0 & pgAdmin 4** – Relational database dan verifikasi data/migrasi.
- **Postman Desktop** – Pengujian fungsional API (manual) dan *load testing* (tab *Performance*).

## Project Structure

Struktur utama project pada Checkpoint 3 telah dipisah secara modular ke dalam layer `models/`, `routes/`, `services/`, `utils/`, dan `tests/`:

```text
REVOSHOP/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── database/
│   │   ├── queries.sql
│   │   ├── schema.sql
│   │   └── seed.sql
│   ├── migrations/
│   │   ├── alembic.ini
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions/
│   │       └── 75bb3fdd2adf_initial_schema.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── category.py
│   │   ├── order.py
│   │   ├── order_item.py
│   │   ├── product.py
│   │   └── user.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth_routes.py
│   │   ├── category_routes.py
│   │   ├── order_item_routes.py
│   │   ├── order_routes.py
│   │   ├── product_routes.py
│   │   └── user_routes.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── category_service.py
│   │   ├── order_item_service.py
│   │   ├── order_service.py
│   │   ├── product_service.py
│   │   └── user_service.py
│   ├── tests/
│   │   ├── conftest.py
│   │   └── test_categories.py
│   └── utils/
│       ├── __init__.py
│       ├── decorators.py
│       ├── helpers.py
│       ├── serializers.py
│       └── validators.py
├── docs/
│   ├── checkpoint-1/
│   ├── checkpoint-2/
│   └── checkpoint-3/
│       ├── Auth/
│       ├── Categories/
│       ├── Load Test/
│       ├── Order Items/
│       ├── Orders/
│       ├── pgAdmin 4/
│       ├── Products/
│       ├── pytest/
│       ├── RBAC/
│       └── Users/
└── README.md
```

## Architecture & Configuration

- **Separation of Concerns:** Endpoint HTTP didefinisikan di `routes/` (*Blueprints*), logika bisnis dan transaksi database dipisah ke `services/`, model ORM dipecah per entitas di `models/`, serta helper, serializer, validator, dan decorator RBAC dipusatkan di `utils/`.
- **Response Format Konsisten:**
  - Sukses (data): `{"status": "success", "data": ...}`
  - Sukses (hapus): `{"status": "success", "message": "..."}`
  - Error: `{"status": "error", "message": "..."}`
- **Database Migration (`75bb3fdd2adf`):** Migrasi sebelumnya digantikan dengan `75bb3fdd2adf_initial_schema.py` yang mendefinisikan seluruh skema 5 tabel (`categories`, `users`, `orders`, `products`, `order_items`) lengkap dengan `UUID` default `gen_random_uuid()`, `TIMESTAMPTZ`, `CHECK` constraints, `UNIQUE (order_id, product_id)`, dan referential actions (`ON UPDATE CASCADE`, `ON DELETE RESTRICT` / `CASCADE`).
- **Environment Variables (`backend/.env.example`):**

```env
DB_USERNAME=postgres
DB_PASSWORD=(your_password)
DB_HOST=localhost
DB_PORT=1111
DB_NAME=revoshop_db
JWT_SECRET_KEY=(your_token)
FLASK_DEBUG=True
```

Aplikasi akan melempar `RuntimeError("JWT_SECRET_KEY not registered!")` apabila `JWT_SECRET_KEY` tidak disetel. `JWT_ACCESS_TOKEN_EXPIRES` disetel ke `1 jam` (`timedelta(hours=1)`).

## Setup & Running Locally

Dari direktori `REVOSHOP/backend` (Windows PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Sesuaikan DB_PASSWORD dan JWT_SECRET_KEY di file .env
flask --app app db upgrade
python app.py
```

Server berjalan secara default di `http://127.0.0.1:5000`. Endpoint `GET /` mengembalikan `"Server is running!"`.

## Authentication, Authorization (RBAC) & Business Rules

- **JWT Auth:** Token dikirim melalui header `Authorization: Bearer <access_token>` dan menyimpan `identity` (`user.id`) serta `additional_claims={"role": user.role}`.
- **Role Default:** Registrasi publik (`POST /auth/register`) maupun pembuatan user oleh admin (`POST /users`) selalu menetapkan `role='customer'`; field `role` pada request body diabaikan untuk mencegah *privilege escalation*.
- **Decorator `@admin_required` (`utils/decorators.py`):** Memverifikasi JWT, mengambil ulang user dari database (`404` jika user sudah dihapus), dan menolak akses non-admin dengan `403 Admin access required`.
- **Ownership Check:** Pada endpoint `/users/<user_id>`, `/orders`, dan `/orders/<order_id>/items`, *customer* hanya dapat mengakses/mengubah data miliknya sendiri (`403 You are not authorized` jika mencoba mengakses resource user lain), sedangkan *admin* memiliki akses penuh.
- **Partial Update (`_UNSET` sentinel):** Pada `PUT /categories/<id>` dan `PUT /products/<id>`, field `description` yang tidak dikirim tetap dipertahankan (tidak tertimpa `null`).
- **Transaksi & Row Locking (`with_for_update()`):**
  - `POST /orders` mengurutkan `product_id` sebelum mengunci baris produk untuk mengurangi risiko *deadlock*, memvalidasi stok, mengurangi `stock`, menyimpan snapshot `unit_price`, dan menghitung `total_price` menggunakan `Decimal`.
  - Penambahan, pembaruan (termasuk pergantian produk), dan penghapusan item pada `order_items` hanya diizinkan saat status order masih `pending` (selain itu mengembalikan `409 Conflict`), menyesuaikan selisih stok produk, dan menghitung ulang `total_price` lewat `COALESCE(SUM(quantity * unit_price), 0)`.
  - `DELETE /orders/<id>` hanya mengizinkan penghapusan order berstatus `pending` sambil mengembalikan stok produk dan melakukan *cascade delete* pada `order_items`; order non-`pending` ditolak dengan `409 Conflict`.
- **Deletion Guards (`RESTRICT`):**
  - User yang masih memiliki `orders` tidak dapat dihapus (`400`).
  - Category yang masih memiliki `products` tidak dapat dihapus (`400`).
  - Product yang masih dirujuk oleh `order_items` tidak dapat dihapus (`400`).

## API Endpoints

### Health Check

| Method | Endpoint | Access | Description |
|---|---|---|---|
| `GET` | `/` | Public | Mengecek status server (`"Server is running!"`). |

### Auth (`/auth`)

| Method | Endpoint | Access | Description | Status Codes |
|---|---|---|---|---|
| `POST` | `/auth/register` | Public | Registrasi akun baru (`role` otomatis `customer`, password di-hash). | `201`, `400` |
| `POST` | `/auth/login` | Public | Login dan mengembalikan `access_token` JWT serta data user. | `200`, `400` |
| `GET` | `/auth/me` | JWT | Mengambil profil user yang sedang login. | `200`, `400`, `401`, `404` |

### Users (`/users`)

| Method | Endpoint | Access | Description | Status Codes |
|---|---|---|---|---|
| `GET` | `/users` | Admin | Menampilkan seluruh user (diurutkan berdasarkan `name` asc). | `200`, `401`, `403`, `404` |
| `GET` | `/users/<user_id>` | Owner / Admin | Menampilkan detail user berdasarkan UUID. | `200`, `400`, `401`, `403`, `404` |
| `POST` | `/users` | Admin | Membuat akun user baru (`role` otomatis `customer`). | `201`, `400`, `401`, `403` |
| `PUT` | `/users/<user_id>` | Owner / Admin | Memperbarui `name`, `email`, dan/atau `password`. | `200`, `400`, `401`, `403`, `404` |
| `DELETE` | `/users/<user_id>` | Owner / Admin | Menghapus user (ditolak jika masih memiliki order). | `200`, `400`, `401`, `403`, `404` |

### Categories (`/categories`)

| Method | Endpoint | Access | Description | Status Codes |
|---|---|---|---|---|
| `GET` | `/categories` | Public | Menampilkan seluruh kategori beserta daftar `products`. | `200` |
| `GET` | `/categories/<category_id>` | Public | Menampilkan detail kategori beserta daftar `products`. | `200`, `400`, `404` |
| `POST` | `/categories` | Admin | Membuat kategori baru (nama unik, maks. 150 karakter). | `201`, `400`, `401`, `403` |
| `PUT` | `/categories/<category_id>` | Admin | Memperbarui kategori (`description` dipertahankan jika tidak dikirim). | `200`, `400`, `401`, `403`, `404` |
| `DELETE` | `/categories/<category_id>` | Admin | Menghapus kategori (ditolak jika masih memiliki produk). | `200`, `400`, `401`, `403`, `404` |

### Products (`/products`)

| Method | Endpoint | Access | Description | Status Codes |
|---|---|---|---|---|
| `GET` | `/products` | Public | Menampilkan seluruh produk (`name` asc, `id` asc). | `200` |
| `GET` | `/products/<product_id>` | Public | Menampilkan detail produk berdasarkan UUID. | `200`, `400`, `404` |
| `POST` | `/products` | Admin | Membuat produk baru (`price` ≥ 0, maks. 2 desimal & `9999999999.99`; `stock` int ≥ 0). | `201`, `400`, `401`, `403` |
| `PUT` | `/products/<product_id>` | Admin | Memperbarui produk (`description` dipertahankan jika tidak dikirim). | `200`, `400`, `401`, `403`, `404` |
| `DELETE` | `/products/<product_id>` | Admin | Menghapus produk (ditolak jika masih ada di `order_items`). | `200`, `400`, `401`, `403`, `404` |

### Orders (`/orders`)

| Method | Endpoint | Access | Description | Status Codes |
|---|---|---|---|---|
| `GET` | `/orders` | JWT | Admin melihat semua order; customer hanya melihat order miliknya (`ordered_at` desc). | `200`, `401`, `404` |
| `GET` | `/orders/<order_id>` | Owner / Admin | Menampilkan detail order beserta `items`. | `200`, `400`, `401`, `403`, `404` |
| `POST` | `/orders` | JWT | Membuat order baru (`pending`), mengunci & mengurangi stok, snapshot `unit_price`. | `201`, `400`, `401`, `404` |
| `PUT` | `/orders/<order_id>` | Admin | Memperbarui status (`pending`, `processing`, `shipped`, `delivered`, `cancelled`). | `200`, `400`, `401`, `403`, `404` |
| `DELETE` | `/orders/<order_id>` | Admin | Menghapus order `pending` dan mengembalikan stok (`409` jika non-`pending`). | `200`, `400`, `401`, `403`, `404`, `409` |

### Order Items (`/orders/order-items` & `/orders/<order_id>/items`)

| Method | Endpoint | Access | Description | Status Codes |
|---|---|---|---|---|
| `GET` | `/orders/order-items` | Admin | Menampilkan seluruh record `order_items`. | `200`, `401`, `403` |
| `GET` | `/orders/<order_id>/items` | Owner / Admin | Menampilkan seluruh item dalam satu order. | `200`, `400`, `401`, `403`, `404` |
| `GET` | `/orders/<order_id>/items/<order_item_id>` | Owner / Admin | Menampilkan detail satu order item (memvalidasi kesesuaian `order_id`). | `200`, `400`, `401`, `403`, `404` |
| `POST` | `/orders/<order_id>/items` | Owner / Admin | Menambah item ke order `pending`, mengurangi stok & hitung ulang total (`409` jika non-`pending`). | `201`, `400`, `401`, `403`, `404`, `409` |
| `PUT` | `/orders/<order_id>/items/<order_item_id>` | Owner / Admin | Mengubah `quantity` atau menukar produk pada order `pending` (`409` jika non-`pending`). | `200`, `400`, `401`, `403`, `404`, `409` |
| `DELETE` | `/orders/<order_id>/items/<order_item_id>` | Owner / Admin | Menghapus item dari order `pending`, mengembalikan stok & hitung ulang total (`409` jika non-`pending`). | `200`, `400`, `401`, `403`, `404`, `409` |

## Unit Testing (`pytest`)

Pengujian otomatis saat ini difokuskan pada modul **Categories CRUD** (`backend/tests/test_categories.py`) menggunakan database PostgreSQL terpisah (`revoshop_test_db`). `conftest.py` memiliki pengaman eksplisit agar `pytest` tidak pernah dijalankan pada database utama `revoshop_db`, dan setiap test membuat lalu menghapus tabel secara terisolasi.

**Cakupan (`25` test cases):**
- `GET /categories` (kosong, terurut alfabetis, field `created_at` & `products`)
- `GET /categories/<id>` (detail beserta relasi `products`, `404` tidak ditemukan, `400` UUID tidak valid)
- `POST /categories` (sukses & trim spasi, `401` tanpa token, `403` customer, validasi nama kosong / duplikat / >150 karakter)
- `PUT /categories/<id>` (update penuh, partial update mempertahankan `description`, `401`, `403`, `404`, UUID invalid, nama kosong / duplikat)
- `DELETE /categories/<id>` (sukses, `401`, `403`, `404`, UUID invalid, terblokir `400` jika masih memiliki produk)

**Cara menjalankan:**

1. Pastikan database `revoshop_test_db` sudah dibuat di PostgreSQL lokal (port `1111`).
2. Dari folder `REVOSHOP/backend` (`venv` aktif):

```powershell
pytest -v
```

**Hasil:** `25 passed in 10.24s` (0 warning).

![pytest Category CRUD](/docs/checkpoint-3/pytest/test_categories.png)

## Load Testing (Postman Performance Tab)

### Lingkungan Pengujian

- **Host:** Lokal satu mesin (`127.0.0.1:5000`), dijalankan dengan Postman Desktop (*Performance tab*), Flask development server (`python app.py`, `FLASK_DEBUG=True`), dan PostgreSQL 19.0 lokal (port `1111`) berjalan bersamaan pada perangkat yang sama.
- **Endpoint yang diuji:** *Read-only hot path* publik — `GET /categories` (`LT Categories`) dan `GET /products` (`LT Products`), dipilih agar merepresentasikan trafik browsing utama tanpa mengotori `revoshop_db` dengan data dummy.

### Ringkasan Hasil Pengujian

| Metrik | Run #1 (`50 VUs`, Fixed 1 menit) | Run #2 (`100 VUs`, Fixed 1 menit) | Run #3 (`200 VUs`, Ramp up 1 menit) |
|---|---:|---:|---:|
| **Total Requests Sent** | 4,734 | 4,400 | 7,430 |
| **Requests / Second** | 76.96 | 70.59 | 119.67 *(termasuk error)* |
| **Avg. Response Time** | 612.11 ms | 1.31 s | 846.11 ms |
| **P90 / P95 / P99** | 745.05 ms / 798.12 ms / 1.04 s | 1.63 s / 1.74 s / 2.02 s | 1.41 s / 1.47 s / 1.59 s |
| **Error %** | 0.00% | 0.00% | 24.83% *(1,845 / 7,430)* |
| **Failure % (assertions)** | 0.00% | 0.00% | 0.00% |
| **Peak CPU % / Memory %** | 76.7% / 83.1% | - | 71.4% / 56.2% |

### Breakdown per Endpoint

| Endpoint | Run | Total Requests | RPS | Error % | Avg (ms) | Min (ms) | Max (ms) | P90 (ms) | P95 (ms) | P99 (ms) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `GET LT Categories` | #1 (`50 VUs`, Fixed) | 2,384 | 38.76 | 0.00% | 640.27 | 97.80 | 1,666.45 | 765.59 | 836.77 | 1,423.58 |
| `GET LT Products` | #1 (`50 VUs`, Fixed) | 2,350 | 38.20 | 0.00% | 583.53 | 79.40 | 1,068.90 | 716.31 | 767.84 | 920.46 |
| `GET LT Categories` | #2 (`100 VUs`, Fixed) | 2,210 | 35.45 | 0.00% | 1,343.44 | 209.40 | 2,494.00 | 1,686.57 | 1,800.11 | 2,204.69 |
| `GET LT Products` | #2 (`100 VUs`, Fixed) | 2,190 | 35.13 | 0.00% | 1,273.99 | 149.15 | 1,886.81 | 1,575.80 | 1,670.67 | 1,796.58 |
| `GET LT Categories` | #3 (`200 VUs`, Ramp up) | 3,765 | 60.64 | 25.31% | 855.62 | 0.01 | 1,911.70 | 1,422.84 | 1,494.32 | 1,608.16 |
| `GET LT Products` | #3 (`200 VUs`, Ramp up) | 3,665 | 59.03 | 24.34% | 836.35 | 0.01 | 1,693.97 | 1,385.71 | 1,450.43 | 1,551.34 |

### Rincian Error (Run #3 – `200 VUs` Ramp up)

- **`ECONNREFUSED Error`:** `1,840` request (`953` pada `GET LT Categories`, `887` pada `GET LT Products`).
- **`ERR_NO_RESPONSE_BEFORE_RUN_END`:** `5` request (seluruhnya pada `GET LT Products` yang masih diproses saat durasi 1 menit berakhir).

### Analisa Temuan

1. **Stabil di `50 VUs`:** Seluruh `4,734` request berhasil tanpa error (`0.00%`), meskipun resource laptop sudah tinggi (`Peak CPU` `76.7%`, `Peak Memory` `83.1%`) karena Postman, Flask, dan PostgreSQL berbagi mesin yang sama.
2. **Titik jenuh (*saturation*) di `100 VUs`:** Seluruh `4,400` request masih berhasil (`0.00%` error), namun menggandakan VU dari `50` ke `100` tidak menaikkan throughput — RPS justru turun sekitar **8,3%** (`76.96` → `70.59`), sementara rata-rata latensi naik **>2×** (`612.11 ms` → `1.31 s`) dan `P99` mendekati dua kali lipat (`1.04 s` → `2.02 s`). Ini menandakan server sudah mencapai kapasitas efektif sekitar ~`70–77 req/s` pada kondisi dev server lokal.
3. **Dampak query relasi di `/categories`:** Di beban tanpa error, `GET /categories` konsisten lebih lambat dari `GET /products` — rata-rata **+9,7%** (`640.27 ms` vs `583.53 ms`, `P99` **+55%**) di `50 VUs`, dan rata-rata **+5,5%** (`1,343.44 ms` vs `1,273.99 ms`, `P99` **+22,7%**) di `100 VUs`. Penyebabnya karena `serialize_category()` mengakses relasi `category.products` untuk setiap kategori tanpa *eager loading* (*N+1 query*).
4. **Breaking point di Run #3 (`200 VUs` Ramp up):** Server tetap memproses `5,585` request sukses (~`75,17%`), namun mulai sekitar `16:22:11` (tepat setelah melewati kisaran kapasitas `100–120 VUs`) antrean koneksi TCP pada Flask dev server penuh sehingga muncul `ECONNREFUSED` di `0.01 ms`. Penolakan instan ini membuat `Avg. response time` tampak turun sementara dan angka `RPS` tampak naik di grafik setelah `16:22:11`, padahal sebagian trafik gagal terhubung.

### Bukti Load Test

**1. Fixed Profile – `50 VUs` (1 menit)**

![Load Test 50 VUs Fixed](/docs/checkpoint-3/Load%20Test/load-test-fixed-50vu.png)

**2. Fixed Profile – `100 VUs` (1 menit)**

![Load Test 100 VUs Fixed](/docs/checkpoint-3/Load%20Test/load-test-fixed-100vu.png)

**3. Ramp Up Profile – `200 VUs` (1 menit) – Summary**

![Load Test 200 VUs Ramp Up Summary](/docs/checkpoint-3/Load%20Test/load-test-rampup-200VU-summary.png)

**4. Ramp Up Profile – `200 VUs` (1 menit) – Errors**

![Load Test 200 VUs Ramp Up Errors](/docs/checkpoint-3/Load%20Test/load-test-rampup-200VU-errors.png)

## Manual API Testing Evidence (Postman)

### Auth

**1. `POST /auth/register`**

![POST auth register](/docs/checkpoint-3/Auth/POST/register.png)

**2. `POST /auth/login` (Admin)**

![POST auth login admin](/docs/checkpoint-3/Auth/POST/login%28admin%29.png)

**3. `POST /auth/login` (Customer)**

![POST auth login customer](/docs/checkpoint-3/Auth/POST/login%28customer%29.png)

**4. `GET /auth/me`**

![GET auth me](/docs/checkpoint-3/Auth/GET/me.png)

### Users

**1. `POST /users` (Admin)**

![POST user admin](/docs/checkpoint-3/Users/POST/user%28admin%29.png)

**2. `GET /users` (Admin)**

![GET all users admin](/docs/checkpoint-3/Users/GET/all-users%28admin%29.png)

**3. `GET /users/<user_id>` (Customer)**

![GET user by id customer](/docs/checkpoint-3/Users/GET/user-by-id%28customer%29.png)

**4. `PUT /users/<user_id>`**

![PUT user by id](/docs/checkpoint-3/Users/PUT/user-by-id.png)

**5. `DELETE /users/<user_id>`**

![DELETE user by id](/docs/checkpoint-3/Users/DELETE/delete-by-id.png)

### Categories

**1. `POST /categories` (Admin)**

![POST category admin](/docs/checkpoint-3/Categories/POST/category%28admin%29.png)

**2. `GET /categories`**

![GET all categories](/docs/checkpoint-3/Categories/GET/all-categories.png)

**3. `GET /categories/<category_id>` (beserta relasi `products`)**

![GET category by id](/docs/checkpoint-3/Categories/GET/category-by-id.png)

**4. `PUT /categories/<category_id>` (Admin)**

![PUT category by id admin](/docs/checkpoint-3/Categories/PUT/category-by-id%28admin%29.png)

**5. `DELETE /categories/<category_id>` (Admin)**

![DELETE category by id admin](/docs/checkpoint-3/Categories/DELETE/category-by-id%28admin%29.png)

### Products

**1. `POST /products` (Admin)**

![POST product admin](/docs/checkpoint-3/Products/POST/product%28admin%29.png)

**2. `GET /products`**

![GET all products](/docs/checkpoint-3/Products/GET/all-products.png)

**3. `GET /products/<product_id>`**

![GET product by id](/docs/checkpoint-3/Products/GET/product-by-id.png)

**4. `PUT /products/<product_id>` (Admin)**

![PUT product by id admin](/docs/checkpoint-3/Products/PUT/product-by-id%28admin%29.png)

**5. `DELETE /products/<product_id>` (Admin)**

![DELETE product by id admin](/docs/checkpoint-3/Products/DELETE/product-by-id%28admin%29.png)

### Orders

**1. `POST /orders` (Customer Authorized)**

![POST order customer](/docs/checkpoint-3/Orders/POST/order%28cust-authz%29.png)

**2. `POST /orders` – Insufficient Stock Guard**

![POST order insufficient stock](/docs/checkpoint-3/Orders/POST/order-insufficientstock%28cust-authz%29.png)

**3. `GET /orders` (Admin)**

![GET all orders admin](/docs/checkpoint-3/Orders/GET/all-orders%28admin%29.png)

**4. `GET /orders` (Customer Authorized)**

![GET orders customer](/docs/checkpoint-3/Orders/GET/orders%28cust-authz%29.png)

**5. `PUT /orders/<order_id>` (Admin)**

![PUT order by id admin](/docs/checkpoint-3/Orders/PUT/order-by-id%28admin%29.png)

**6. `DELETE /orders/<order_id>` – Pending Order (berhasil & stok dikembalikan)**

![DELETE pending order](/docs/checkpoint-3/Orders/DELETE/order-pending.png)

**7. `DELETE /orders/<order_id>` – Non-Pending Order (`409 Conflict`)**

![DELETE non-pending order](/docs/checkpoint-3/Orders/DELETE/order-nonpending.png)

### Order Items

**1. `GET /orders/order-items` (Admin)**

![GET all order items admin](/docs/checkpoint-3/Order%20Items/GET/all-order-items%28admin%29.png)

**2. `GET /orders/<order_id>/items` (Customer Authorized)**

![GET order items customer](/docs/checkpoint-3/Order%20Items/GET/order-items%28cust-authz%29.png)

**3. `POST /orders/<order_id>/items`**

![POST order item by order id](/docs/checkpoint-3/Order%20Items/POST/order-item-by-order-id.png)

**4. `PUT /orders/<order_id>/items/<order_item_id>`**

![PUT order item by id](/docs/checkpoint-3/Order%20Items/PUT/order-item-by-id.png)

**5. `DELETE /orders/<order_id>/items/<order_item_id>`**

![DELETE order item by id](/docs/checkpoint-3/Order%20Items/DELETE/order-item-by-id.png)

### RBAC Verification

**Akses ditolak (`403`) menggunakan token user yang berbeda**

![RBAC different token user](/docs/checkpoint-3/RBAC/different-token-user.png)

## Database Verification (pgAdmin 4)

**1. Alembic Migration Version (`75bb3fdd2adf`)**

![pgAdmin alembic_version](/docs/checkpoint-3/pgAdmin%204/alembic_version.png)

**2. Tabel `users`**

![pgAdmin users](/docs/checkpoint-3/pgAdmin%204/users.png)

**3. Tabel `categories`**

![pgAdmin categories](/docs/checkpoint-3/pgAdmin%204/categories.png)

**4. Tabel `products`**

![pgAdmin products](/docs/checkpoint-3/pgAdmin%204/products.png)

**5. Tabel `orders`**

![pgAdmin orders](/docs/checkpoint-3/pgAdmin%204/orders.png)

**6. Tabel `order_items`**

![pgAdmin order_items](/docs/checkpoint-3/pgAdmin%204/order_items.png)

## Known Notes & Next Improvements

- **Deployment Readiness:** Mengganti built-in Flask development server (`FLASK_DEBUG=True`) dengan WSGI server produksi seperti **Gunicorn** (multi-worker) serta menyetel konfigurasi *connection pool* SQLAlchemy (`SQLALCHEMY_ENGINE_OPTIONS`).
- **Optimasi Query:** Menambahkan *eager loading* (`selectinload(Category.products)`) pada query `GET /categories` untuk menghilangkan pola *N+1 query*.
- **Konsistensi Kode Kecil:**
  - `POST /auth/login` saat ini mengembalikan `400` untuk kredensial salah karena mengikuti blok `except ValueError` (dapat disesuaikan ke `401 Unauthorized`).
  - `GET /orders/<order_id>/items/<order_item_id>` memiliki pesan minor `"Order items not found"` (bentuk jamak).
  - Menambahkan rollback eksplisit pada `except ValueError` di `create_order()` setelah `db.session.flush()`.
- **Perluasan Unit Test:** Menambahkan `pytest` suite untuk modul `auth`, `users`, `products`, `orders`, dan `order_items` pada iterasi/branch terpisah setelah Checkpoint 3.