<?php
// login.php · Formulario de inicio de sesión.
// Envía los datos a validar.php. Si el login falla, validar.php vuelve aquí con ?error=1
session_start();

// Si ya hay una sesión iniciada, no tiene sentido volver a identificarse
if (isset($_SESSION['usuario'])) {
    header('Location: bienvenida.php');
    exit;
}

$error = isset($_GET['error']);
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Iniciar sesión</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>
    <h1>Iniciar sesión</h1>

    <?php if ($error): ?>
        <p class="error">Usuario o contraseña incorrectos.</p>
    <?php endif; ?>

    <form action="validar.php" method="post">
        <label for="usuario">Usuario</label>
        <input type="text" id="usuario" name="usuario" required autofocus>

        <label for="password">Contraseña</label>
        <input type="password" id="password" name="password" required>

        <button type="submit">Entrar</button>
    </form>
</body>
</html>
