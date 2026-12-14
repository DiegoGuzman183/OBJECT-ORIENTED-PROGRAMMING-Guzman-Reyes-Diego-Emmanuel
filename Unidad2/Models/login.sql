-- Lab 7.1 - MySQL / MariaDB. Safe to rerun: existing users are preserved.
CREATE DATABASE IF NOT EXISTS login_system_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE login_system_db;
CREATE TABLE IF NOT EXISTS users (
    id_user INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(256) NOT NULL,
    nombre VARCHAR(50) NOT NULL
) ENGINE=InnoDB;
INSERT INTO users (username, password, nombre)
SELECT 'admin', 'admin123', 'Administrador'
WHERE NOT EXISTS (SELECT 1 FROM users WHERE username = 'admin');
