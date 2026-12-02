<?php
session_start();
// Desactivamos las excepciones de MySQLi: los errores se comprueban a mano
// mirando el valor devuelto por cada función (false = error).
mysqli_report(MYSQLI_REPORT_OFF);

const DB_HOST = 'mysql';
const DB_USER = 'concesionario';
const DB_PASS = 'comomola';
const DB_NAME = 'concesionario';

/** Abre la conexión o detiene el script mostrando el error. */
function conectar()
{
    $conexion = mysqli_connect(DB_HOST, DB_USER, DB_PASS, DB_NAME);
    
    if (!$conexion) {
        error_log('Error de conexión: ' . mysqli_connect_error());
        exit('<p>No se puede conectar con la base de datos. Inténtalo más tarde.</p>');
    }
    
    mysqli_set_charset($conexion, 'utf8mb4');
    return $conexion;
}

/** Escapa texto para mostrarlo en HTML. */
function e($valor)
{
    return htmlspecialchars((string) $valor, ENT_QUOTES, 'UTF-8');
}

/** Muestra un mensaje con estilo: tipo = ok | error | info. */
function mensaje($texto, $tipo = 'info')
{
    if (!in_array($tipo, ['ok', 'error', 'info'], true)) {
        $tipo = 'info';
    }
    echo '<div class="mensaje ' . $tipo . '">' . e($texto) . '</div>';
}

/** Formatea una fecha AAAA-MM-DD como DD/MM/AAAA. */
function fecha_es($fecha)
{
    return date('d/m/Y', strtotime($fecha));
}

/** Formatea los kilómetros con separador de miles. */
function kms_es($kms)
{
    return number_format((int) $kms, 0, ',', '.') . ' km';
}

/** Cabecera HTML común con el menú. */
function cabecera($titulo)
{
    $actual = basename($_SERVER['PHP_SELF']);
    $menu = [
        'listar.php'    => 'Listado',
        'insertar.php'  => 'Nuevo vehículo',
        'busca_kms.php' => 'Buscar por kms',
    ];

    echo '<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>' . e($titulo) . ' · Concesionario</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>
<header>
    <div class="contenido">
        <div class="logo">🚗 Concesionario</div>
        <nav>';

    foreach ($menu as $pagina => $texto) {
        $clase = $pagina === $actual ? ' class="activo"' : '';
        echo "<a href=\"{$pagina}\"{$clase}>{$texto}</a>";
    }

    echo '</nav>
    </div>
</header>
<main>
    <h1>' . e($titulo) . '</h1>
';
}

function pie()
{
    echo '</main>
<footer>Ejercicio PHP + MySQLi · Consultas preparadas con mysqli_execute_query()</footer>
</body>
</html>
';
}
