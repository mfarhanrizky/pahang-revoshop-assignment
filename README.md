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
