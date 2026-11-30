CREATE DATABASE IF NOT EXISTS miniso_citas_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE miniso_citas_db;

CREATE TABLE valores_citas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    edad_minima INT NOT NULL,
    edad_maxima INT NOT NULL,
    valor DECIMAL(10, 2) NOT NULL
);

CREATE TABLE citas_medicas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipo_identificacion ENUM('RC', 'TI', 'CC') NOT NULL,
    numero_identificacion VARCHAR(20) NOT NULL,
    primer_nombre VARCHAR(50) NOT NULL,
    segundo_nombre VARCHAR(50) NULL,
    primer_apellido VARCHAR(50) NOT NULL,
    segundo_apellido VARCHAR(50) NULL,
    fecha_nacimiento DATE NOT NULL,
    edad INT NOT NULL,
    consultorio VARCHAR(20) NOT NULL,
    fecha_cita DATE NOT NULL,
    hora_cita TIME NOT NULL,
    valor_cita DECIMAL(10, 2) NOT NULL
);

INSERT INTO valores_citas (edad_minima, edad_maxima, valor)
VALUES
    (0, 12, 25000.00),
    (13, 17, 20000.00),
    (18, 150, 30000.00);