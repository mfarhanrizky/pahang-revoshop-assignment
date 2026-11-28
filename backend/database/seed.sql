-- Inserting data to users table
INSERT INTO users (
    name,
    email,
    hashed_password
)
VALUES
    ('Andi Saputra', 'andi@gmail.com', 'hash-andi'),
	('Budi Santoso', 'budi@gmail.com', 'hash-budi'),
	('Citra Lestari', 'citra@gmail.com', 'hash-citra'),
	('Dinda Putri',	'dinda@gmail.com', 'hash-dinda'),
    ('Eko Pratama', 'eko@gmail.com', 'hash-eko');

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
    ('ab92c7f3-352f-4c41-9ff7-f8f56bb383a4', 'Wireless Mouse', 'Mouse nirkabel untuk komputer', 150000, 25),
    ('ab92c7f3-352f-4c41-9ff7-f8f56bb383a4', 'Mechanical Keyboard', DEFAULT, 450000, 10),
    ('ab92c7f3-352f-4c41-9ff7-f8f56bb383a4', 'USB-C Hub', 'Hub USB-C dengan beberapa port', 275000, 15),
    ('a3bf00e9-b848-498a-856d-80f5a595c40e', 'Casual T-Shirt', DEFAULT, 85000, 40),
    ('a3bf00e9-b848-498a-856d-80f5a595c40e', 'Running Shoes', 'Sepatu untuk aktivitas olahraga', 550000, 12),
    ('a3bf00e9-b848-498a-856d-80f5a595c40e', 'Backpack', 'Tas ransel untuk aktivitas sehari-hari', 220000, 20),
    ('6d1921f6-d48a-4b5c-b467-90b2f64928eb', 'Desk Lamp', 'Lampu meja untuk ruang kerja', 175000, 18),
    ('df4cdd61-f602-43e4-9995-9a57a6c1e6dd', 'Water Bottle', 'Botol minum untuk aktivitas olahraga', 65000, 30),
    ('df4cdd61-f602-43e4-9995-9a57a6c1e6dd', 'Yoga Mat', 'Matras untuk latihan yoga', 130000, 14),
    ('f728043b-85b4-4b79-9ff7-59f674380490', 'Clean Code', 'Buku tentang praktik pemrograman yang baik', 120000, 8);


SELECT * FROM orders;
-- Inserting data for orders
INSERT INTO orders (
    user_id,
    total_price,
    status
)
VALUES
    ('211af239-6b24-4508-b41c-ad50e238a0de', 600000, 'delivered'),
    ('11e2a8e0-b2b9-4231-bb71-75f71dbefb77', 85000, 'pending'),
    ('37dc88ca-af76-4f77-b3a2-10017112bac2', 550000, 'shipped'),
    ('211af239-6b24-4508-b41c-ad50e238a0de', 305000, 'processing'),
    ('ae7c2859-c3af-432e-b039-b47e962bbf6e', 495000, 'delivered'),
    ('9af9d6b3-044c-4c48-bac0-bfb9525ca95b', 120000, 'cancelled'),
    ('11e2a8e0-b2b9-4231-bb71-75f71dbefb77', 260000, 'pending');