<?php
// validar.php · Comprueba el usuario y la contraseña contra la tabla usuarios.
// Si son correctos, crea la sesión y lleva a bienvenida.php.
// Si no, vuelve al formulario: login.php?error=1
session_start();
require 'conexion.php';

// 1. Solo se aceptan datos enviados por POST desde el formulario
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Location: login.php');
    exit;
}

$usuario  = trim($_POST['usuario'] ?? '');
$password = $_POST['password'] ?? '';
$conexion = conectar();

// 2. Buscar al usuario con una consulta preparada (evita la inyección SQL)
$stmt = mysqli_prepare($conexion, 'SELECT id, usuario, nombre, password FROM usuarios WHERE usuario = ?');
mysqli_stmt_bind_param($stmt, 's', $usuario);
mysqli_stmt_execute($stmt);
$fila = mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));   // null si no existe
mysqli_stmt_close($stmt);
mysqli_close($conexion);

// 3. Comprobar la contraseña escrita contra el hash guardado
if ($fila && password_verify($password, $fila['password'])) {
    // Login correcto
    session_regenerate_id(true);          // nuevo identificador de sesión (evita robos de sesión)
    $_SESSION['usuario'] = $fila['usuario'];
    $_SESSION['nombre']  = $fila['nombre'];
    header('Location: listar.php');
    exit;
}

// 4. Login incorrecto: el mismo mensaje tanto si falla el usuario como la contraseña
header('Location: login.php?error=1');
exit;
