CREATE DATABASE IF NOT EXISTS restaurante_fossy CHARACTER SET utf8mb4;
USE restaurante_fossy;

CREATE TABLE IF NOT EXISTS categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS platos (
    id_plato INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    id_categoria INT NOT NULL,
    imagen VARCHAR(255),
    FOREIGN KEY (id_categoria) REFERENCES categorias(id_categoria)
);

CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    telefono VARCHAR(30) NOT NULL,
    correo VARCHAR(120)
);

INSERT IGNORE INTO categorias (id_categoria, nombre) VALUES
(1, 'Entradas'),
(2, 'Platos Fuertes'),
(3, 'Bebidas Naturales'),
(4, 'Postres');

INSERT IGNORE INTO platos (id_plato, nombre, precio, id_categoria, imagen) VALUES
(1, 'Empanadas Antioqueñas x4', 12000, 1, ''),
(2, 'Chicharrón Carnudo con Arepa', 18000, 1, ''),
(3, 'Bandeja Paisa Tradicional', 34000, 2, ''),
(4, 'Cazuela de Frijoles Montañera', 28000, 2, ''),
(5, 'Trucha al Ajillo con Patacón', 32000, 2, ''),
(6, 'Limonada de Coco', 9500, 3, ''),
(7, 'Jugo de Lulo en Leche', 7500, 3, ''),
(8, 'Brevas con Arequipe y Queso', 11000, 4, '');

INSERT IGNORE INTO clientes (id_cliente, nombre, telefono, correo) VALUES
(1, 'Carlos Andrés Restrepo', '3104589214', 'crestrepo84@gmail.com'),
(2, 'Mariana Gómez Zapata', '3147823091', 'marianagomez.z@hotmail.com'),
(3, 'Jorge Iván Montoya', '3206194832', 'jmontoya.env@gmail.com'),
(4, 'Diana Carolina Vélez', '3019451278', 'dvelez.arq@gmail.com');