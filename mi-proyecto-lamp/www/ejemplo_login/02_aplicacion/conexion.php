<?php
// conexion.php · Conexión con la base de datos «aplicacion».
// La incluyen las páginas que consultan la base de datos (validar.php).
// El servidor es «mysql», el nombre del servicio Docker de la base de datos.

const BD_SERVIDOR   = 'mysql';
const BD_USUARIO    = 'aplicacion';
const BD_CONTRASENA = 'clave_app';
const BD_NOMBRE     = 'aplicacion';

try {
    $conexion = mysqli_connect(BD_SERVIDOR, BD_USUARIO, BD_CONTRASENA, BD_NOMBRE);
    mysqli_set_charset($conexion, 'utf8mb4');
} catch (mysqli_sql_exception $e) {
    // Desde PHP 8.1 mysqli lanza excepciones. Al usuario no se le dan detalles.
    error_log('Error de conexión: ' . $e->getMessage());
    exit('<p>No se puede conectar con la base de datos. Inténtalo más tarde.</p>');
}
