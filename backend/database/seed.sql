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

SELECT * FROM order_items;
-- Inserting data for order_items
INSERT INTO order_items (
    order_id,
    product_id,
    quantity,
    unit_price
)
VALUES
    ('24343b64-0e56-4740-b88c-46dccf6f83d0', 'f51fcc7f-b083-47c7-9193-d0c75026a3c2', 1, 450000),
    ('24343b64-0e56-4740-b88c-46dccf6f83d0', 'bef9ac82-385d-41f3-91d2-97a413eb610b', 1, 150000),
    ('67c39366-9bd1-4112-8029-b9ba78e667e1', '863528a4-f6ae-4798-a957-e5d41c069fad', 1, 85000),
    ('3cc3a776-901a-4d8f-8142-65d95a061692', 'ea6ec2f6-474c-434f-8de1-8ab79e498131', 1, 550000),
    ('e9d6f735-5b91-4778-ab93-21eeb81736aa', 'af736dda-7525-4992-bd21-22326577bc77', 1, 175000),
    ('e9d6f735-5b91-4778-ab93-21eeb81736aa', '1dc83d7c-b643-4d5d-96ba-b55cc2253094', 2, 65000),
    ('455a423d-c729-4587-9f16-618af3db63e5', 'db24b44d-6f7c-45c6-bc7b-1f113390cadc', 1, 220000),
    ('455a423d-c729-4587-9f16-618af3db63e5', 'f5e97cbb-07ab-4200-8819-7b61ce6cbce3', 1, 275000),
    ('64186dc6-38c2-4ffa-8089-764a665e67a0', '950d3116-c1da-43ed-91af-bb37b97b4224', 1, 120000),
    ('55ba6a00-fbb0-4a19-b694-03cf46ef3af5', 'bacc3015-9001-4b9e-a08f-f93ddd82ca23', 1, 130000),
    ('55ba6a00-fbb0-4a19-b694-03cf46ef3af5', 'af736dda-7525-4992-bd21-22326577bc77', 1, 130000);