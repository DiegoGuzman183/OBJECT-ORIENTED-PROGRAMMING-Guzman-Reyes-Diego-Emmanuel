USE login_system_db;
CREATE TABLE IF NOT EXISTS products (
    id_product INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL CHECK (price >= 0),
    stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
-- Insert each sample only if its name is not already present.
INSERT INTO products (name, price, stock)
SELECT 'Laptop HP', 12500.50, 10
WHERE NOT EXISTS (SELECT 1 FROM products WHERE name = 'Laptop HP');
INSERT INTO products (name, price, stock)
SELECT 'Mouse Inalámbrico', 350.00, 25
WHERE NOT EXISTS (SELECT 1 FROM products WHERE name = 'Mouse Inalámbrico');
INSERT INTO products (name, price, stock)
SELECT 'Teclado Mecánico', 850.00, 15
WHERE NOT EXISTS (SELECT 1 FROM products WHERE name = 'Teclado Mecánico');
INSERT INTO products (name, price, stock)
SELECT 'Monitor HP', 4000.00, 10
WHERE NOT EXISTS (SELECT 1 FROM products WHERE name = 'Monitor HP');
INSERT INTO products (name, price, stock)
SELECT 'Teclado', 200.00, 10
WHERE NOT EXISTS (SELECT 1 FROM products WHERE name = 'Teclado');
