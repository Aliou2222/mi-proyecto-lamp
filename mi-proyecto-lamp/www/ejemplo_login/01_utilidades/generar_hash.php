<?php
// generar_hash.php · Calcula el hash de una contraseña para guardarlo en la tabla usuarios.
// Uso en el navegador:  generar_hash.php?clave=miclave
// Uso en la terminal:   php generar_hash.php miclave
// Herramienta para el profesorado y para practicar: no la dejes en un servidor real.

$clave = $argv[1] ?? $_GET['clave'] ?? '';

if ($clave === '') {
    exit("Indica una contraseña: generar_hash.php?clave=miclave\n");
}

// PASSWORD_DEFAULT usa bcrypt. Cada llamada genera una sal aleatoria distinta,
// así que el hash cambia aunque la contraseña sea la misma.
$hash = password_hash($clave, PASSWORD_DEFAULT);

header('Content-Type: text/plain; charset=UTF-8');
echo "Contraseña: $clave\n";
echo "Hash:       $hash\n";
echo "Longitud:   " . strlen($hash) . " caracteres\n";
echo "Comprobación con password_verify(): " . (password_verify($clave, $hash) ? 'correcta' : 'incorrecta') . "\n";
