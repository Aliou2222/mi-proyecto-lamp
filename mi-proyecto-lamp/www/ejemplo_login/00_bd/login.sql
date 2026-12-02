-- ============================================================
-- Base de datos del ejemplo de login: aplicacion
-- Se importa en el servicio Docker «mysql» desde la terminal con:
--     docker compose exec -T mysql mysql -u root -p < login.sql
-- Sin Docker (Ubuntu/Debian):  sudo mariadb < login.sql
-- ============================================================
SET NAMES utf8mb4;

DROP DATABASE IF EXISTS aplicacion;
CREATE DATABASE aplicacion CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci;
USE aplicacion;

CREATE TABLE usuarios (
    id        INT UNSIGNED NOT NULL AUTO_INCREMENT,
    usuario   VARCHAR(30)  NOT NULL,      -- nombre con el que se inicia sesión
    nombre    VARCHAR(80)  NOT NULL,      -- nombre completo para mostrar
    password  VARCHAR(255) NOT NULL,      -- hash de password_hash(), nunca la contraseña
    PRIMARY KEY (id),
    UNIQUE KEY uk_usuario (usuario)
);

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

-- Usuario de la aplicación: solo puede leer la tabla usuarios
-- ('%' permite conectarse desde el contenedor de PHP)
CREATE USER IF NOT EXISTS 'aplicacion'@'%' IDENTIFIED BY 'clave_app';
GRANT SELECT ON aplicacion.usuarios TO 'aplicacion'@'%';
FLUSH PRIVILEGES;
