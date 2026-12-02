-- ============================================================
--  Base de datos: concesionario
--  Ejercicio PHP 8.5 + MySQLi (consultas preparadas)
-- ============================================================

DROP DATABASE IF EXISTS concesionario;
CREATE DATABASE concesionario
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_spanish_ci;

USE concesionario;

CREATE TABLE vehiculos (
    matricula VARCHAR(10)  NOT NULL,
    marca     VARCHAR(30)  NOT NULL,
    modelo    VARCHAR(50)  NOT NULL,
    fecha     DATE         NOT NULL,
    kms       INT UNSIGNED NOT NULL DEFAULT 0,
    PRIMARY KEY (matricula)
) ENGINE = InnoDB;

INSERT INTO vehiculos (matricula, marca, modelo, fecha, kms) VALUES
('1234ABC', 'Seat',       'Ibiza',      '2018-03-15',  85000),
('2345BCD', 'Renault',    'Clio',       '2019-07-22',  62000),
('3456CDF', 'Volkswagen', 'Golf',       '2020-01-10',  45000),
('4567DFG', 'Toyota',     'Corolla',    '2021-05-05',  30000),
('5678FGH', 'Peugeot',    '308',        '2017-11-30', 120000),
('6789GHJ', 'Ford',       'Focus',      '2016-09-18', 150000),
('7890HJK', 'Kia',        'Sportage',   '2022-02-14',  18000),
('8901JKL', 'Hyundai',    'Tucson',     '2023-06-01',   9000),
('9012KLM', 'BMW',        'Serie 3',    '2019-04-25',  70000),
('0123LMN', 'Dacia',      'Sandero',    '2024-01-20',   5000);


-- Contraseñas de prueba (solo para clase):
--   ana   / ana1234
--   luis  / luis1234
--   marta / marta1234
-- Los hashes se han generado con password_hash() (bcrypt, coste 12).
-- Para crear otros, usa 01_utilidades/generar_hash.php
INSERT INTO usuarios (usuario, nombre, password) VALUES
('ana',   'Ana García Soler',   '$2y$12$LscAerOqHVA7FSXA8mRoTe0/uelJilD31CeFx.98xQHlkk4/0WZu6'),
('luis',  'Luis Navarro Peris', '$2y$12$QUk0P67btdUDyagFqSv3n.TmIh2uL4rN1IqLx/NrlUfSVzKvs/JOi'),
('marta', 'Marta Ibáñez Vidal', '$2y$12$FrGrL.HKyI5UtZeBDiIdg.bZUXL39I2HXT/40KRPVwp8.d/7K8p26');



-- Usuario de la aplicación (opcional, recomendado en lugar de root)
CREATE USER IF NOT EXISTS 'concesionario'@'localhost' IDENTIFIED BY 'concesionario';
GRANT SELECT, INSERT, UPDATE, DELETE ON concesionario.* TO 'concesionario'@'localhost';
FLUSH PRIVILEGES;
