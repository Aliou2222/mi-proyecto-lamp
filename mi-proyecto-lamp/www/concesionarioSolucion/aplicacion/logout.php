<?php
// logout.php · Cierra la sesión y vuelve al formulario de login.
session_start();

$_SESSION = [];                       // 1. vaciar los datos de la sesión

if (ini_get('session.use_cookies')) { // 2. borrar la cookie de sesión del navegador
    $p = session_get_cookie_params();
    setcookie(session_name(), '', time() - 42000, $p['path'], $p['domain'], $p['secure'], $p['httponly']);
}

session_destroy();                    // 3. destruir la sesión en el servidor

header('Location: login.php');
exit;
