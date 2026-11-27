# REVOSHOP - DATABASE DESIGN

## Checkpoint 1

### Struktur Tabel Database

- `users` – Menyimpan informasi akun pengguna.
- `categories` – Menyimpan informasi kategori produk.
- `products` – Menyimpan informasi produk dan memiliki relasi *many-to-one* dengan tabel `categories`.
- `orders` – Menyimpan informasi pesanan yang dibuat oleh pengguna.
- `order_items` – Merupakan tabel penghubung (*junction table*) antara tabel `orders` dan `products`, yang merepresentasikan relasi *many-to-many*. Tabel ini juga menyimpan detail setiap produk dalam pesanan, seperti jumlah dan harga.

### Tabel Users

| Field | TYPE | CONSTRAINTS | DEFAULT |
|-------|------|-------------|:-------:|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `name` | `VARCHAR(150)` | `NOT NULL` | - |
| `email` | `VARCHAR(255)` | `NOT NULL, UNIQUE` | - |
| `hashed_password` | `TEXT` | `NOT NULL` | - |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |

### Tabel Categories

| Field | TYPE | CONSTRAINTS | DEFAULT |
|-------|------|-------------|:-------:|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `name` | `VARCHAR(150)` | `NOT NULL, UNIQUE` | - |
| `description` | `TEXT` | - | `NULL` |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |

### Tabel Products

| Field | TYPE | CONSTRAINTS | DEFAULT |
|-------|------|-------------|:-------:|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `category_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES categories(id), ON UPDATE CASCADE, ON DELETE RESTRICT` | - |
| `name` | `VARCHAR(150)` | `NOT NULL` | - |
| `description` | `TEXT` | - | `NULL` |
| `price` | `NUMERIC(12,2)` | `NOT NULL, CHECK (price >= 0)` | - |
| `stock` | `INT` | `NOT NULL, CHECK (stock >= 0)` | `0` |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |

### Tabel Orders

| Field | TYPE | CONSTRAINTS | DEFAULT |
|-------|------|-------------|:-------:|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `user_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES users(id), ON UPDATE CASCADE, ON DELETE RESTRICT` | - |
| `total_price` | `NUMERIC(12,2)` | `NOT NULL, CHECK (total_price >= 0)` | - |
| `status` | `VARCHAR(20)` | `NOT NULL, CHECK (status IN ('pending', 'processing', 'shipped', 'delivered', 'cancelled'))` | `'pending'` |
| `ordered_at` | `TIMESTAMPTZ` | `NOT NULL` | `NOW()` |

### Tabel Order Items

| Field | TYPE | CONSTRAINTS | DEFAULT |
|-------|------|-------------|:-------:|
| `id` | `UUID` | `PRIMARY KEY` | `gen_random_uuid()` |
| `order_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES orders(id), ON UPDATE CASCADE, ON DELETE CASCADE` | - |
| `product_id` | `UUID` | `NOT NULL, FOREIGN KEY REFERENCES products(id), ON UPDATE CASCADE, ON DELETE RESTRICT` | - |
| `quantity` | `INT` | `NOT NULL, CHECK (quantity > 0)` | - |
| `unit_price` | `NUMERIC(12,2)` | `NOT NULL, CHECK (unit_price >= 0)` | - |

**Additional Constraint**

| Constraint |
|------------|
| `UNIQUE (order_id, product_id)` |

Constraint ini memastikan bahwa **produk yang sama** tidak tercatat lebih dari satu kali dalam pesanan yang sama.

### Alur Pembuatan Tabel
- users & orders -> categories & products -> order_items