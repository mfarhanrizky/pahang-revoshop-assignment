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

SELECT * FROM categories;