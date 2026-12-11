-- Inserting data to users table
INSERT INTO users (
    name,
    email,
    password_hash
)
VALUES
    ('Andi Saputra', 'andi@gmail.com', 'hash-andi-seed'),
	('Budi Santoso', 'budi@gmail.com', 'hash-budi-seed'),
	('Citra Lestari', 'citra@gmail.com', 'hash-citra-seed'),
	('Dinda Putri',	'dinda@gmail.com', 'hash-dinda-seed'),
    ('Eko Pratama', 'eko@gmail.com', 'hash-eko-seed');

-- Inserting data to categories table
INSERT INTO categories (
    name,
    description
)
VALUES
    ('Electronics', 'Perangkat elektronik dan gadget'),
    ('Fashion', 'Pakaian dan aksesori'),
    ('Home & Living', 'Perlengkapan rumah tangga'),
    ('Sports', DEFAULT),
    ('Books', 'Buku dan alat tulis');

-- Inserting data for products table
INSERT INTO products (
    category_id,
    name,
    description,
    price,
    stock
)
VALUES
    ('e9a41c2f-25a5-42b8-bfc6-d44157efc8bb', 'Wireless Mouse', 'Mouse nirkabel untuk komputer', 150000, 25),
    ('e9a41c2f-25a5-42b8-bfc6-d44157efc8bb', 'Mechanical Keyboard', DEFAULT, 450000, 10),
    ('e9a41c2f-25a5-42b8-bfc6-d44157efc8bb', 'USB-C Hub', 'Hub USB-C dengan beberapa port', 275000, 15),
    ('36673689-def0-4c1d-af83-625fe131f493', 'Casual T-Shirt', DEFAULT, 85000, 40),
    ('36673689-def0-4c1d-af83-625fe131f493', 'Running Shoes', 'Sepatu untuk aktivitas olahraga', 550000, 12),
    ('36673689-def0-4c1d-af83-625fe131f493', 'Backpack', 'Tas ransel untuk aktivitas sehari-hari', 220000, 20),
    ('0bd0b0e6-e908-48e4-9030-c879102badb1', 'Desk Lamp', 'Lampu meja untuk ruang kerja', 175000, 18),
    ('70ea5215-2919-4005-856b-f1137e970653', 'Water Bottle', 'Botol minum untuk aktivitas olahraga', 65000, 30),
    ('70ea5215-2919-4005-856b-f1137e970653', 'Yoga Mat', 'Matras untuk latihan yoga', 130000, 14),
    ('507cc454-20a3-4644-9e0b-f5b56bcce41b', 'Clean Code', 'Buku tentang praktik pemrograman yang baik', 120000, 8);

-- Inserting data for orders
INSERT INTO orders (
    user_id,
    total_price,
    status
)
VALUES
    ('5e4284f7-16b2-4bf4-84f8-559a25bfa69e', 600000, 'delivered'),
    ('eb038ee2-1e2c-45dd-8a7e-0e6ff7c10d5e', 85000, 'pending'),
    ('90c10719-84b5-4308-892a-b2c5dabeb16f', 550000, 'shipped'),
    ('5e4284f7-16b2-4bf4-84f8-559a25bfa69e', 305000, 'processing'),
    ('71bdbe9a-4360-4bea-8a70-fafce84b94de', 495000, 'delivered'),
    ('979813e2-5181-4f81-88bf-3d2383c04b76', 120000, 'cancelled'),
    ('eb038ee2-1e2c-45dd-8a7e-0e6ff7c10d5e', 260000, 'pending');

-- Inserting data for order_items
INSERT INTO order_items (
    order_id,
    product_id,
    quantity,
    unit_price
)
VALUES
    ('dba39083-fefa-411b-a957-23471c0251c7', '8d5a8147-bd6f-4515-863c-f7ee2b530f46', 1, 450000),
    ('dba39083-fefa-411b-a957-23471c0251c7', '7f4682a1-0fb5-489a-8412-560d025dc287', 1, 150000),
    ('86025f3d-b78c-4b77-bf84-cce46d0bd4b2', '80d84a5b-f791-4d29-96b0-76bc8fdbf751', 1, 85000),
    ('446c5216-8675-49f4-b50c-86ddb0562afa', '0249ea4d-eced-4a55-9568-3d8ea7c5c630', 1, 550000),
    ('6bbdd35d-1d9e-4e68-8bfc-efb5c1e04acc', 'cbbb8427-2b2e-4ca1-9ef0-9c768f658a8e', 1, 175000),
    ('6bbdd35d-1d9e-4e68-8bfc-efb5c1e04acc', '866eb393-f85e-4c33-86eb-74a728fece36', 2, 65000),
    ('8aa71427-606e-4bed-892b-5eff1c417d2d', 'c33e4c30-9339-410e-8f44-889431ec1472', 1, 220000),
    ('8aa71427-606e-4bed-892b-5eff1c417d2d', 'a6759f91-d830-41f2-b0bc-18264906a93e', 1, 275000),
    ('613edfe7-7eec-4137-b82e-39f60717cd4e', '93c72d0b-1217-4749-9c55-d1bf629094e5', 1, 120000),
    ('4a4766dd-e75b-4c1c-b85d-c4caba3d6fee', '9da983c9-cc15-4716-9165-6bb4fbb1617b', 1, 130000),
    ('4a4766dd-e75b-4c1c-b85d-c4caba3d6fee', 'cbbb8427-2b2e-4ca1-9ef0-9c768f658a8e', 1, 130000);