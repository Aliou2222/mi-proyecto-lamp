<?php
// bienvenida.php · Página privada: solo se ve después de iniciar sesión.
// Muestra el nombre de usuario guardado en la sesión por validar.php
session_start();

// Sin sesión iniciada, vuelta al formulario de login
if (!isset($_SESSION['usuario'])) {
    header('Location: login.php');
    exit;
}

$usuario = $_SESSION['usuario'];
$nombre  = $_SESSION['nombre'];
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Bienvenida</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>
    <h1>Hola, <?= htmlspecialchars($usuario) ?></h1>
    <p>Has iniciado sesión como <strong><?= htmlspecialchars($nombre) ?></strong>.</p>
    <p>Estos datos se han leído de la sesión, no de la base de datos.</p>
    <p><a href="logout.php">Cerrar sesión</a></p>
</body>
</html>
