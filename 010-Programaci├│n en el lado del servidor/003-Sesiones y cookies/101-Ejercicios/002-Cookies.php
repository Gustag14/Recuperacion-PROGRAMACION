<?php
// Manejo de cookies en PHP
$accion = $_GET['accion'] ?? '';

if ($accion === 'guardar') {
    $tema = htmlspecialchars($_POST['tema'] ?? 'claro');
    setcookie('tema', $tema, time() + 3600 * 24 * 30, '/'); // 30 días
    echo "<p>Preferencia guardada en cookie.</p>";
}

if ($accion === 'borrar') {
    setcookie('tema', '', time() - 1, '/');
    echo "<p>Cookie eliminada.</p>";
}

$tema_actual = $_COOKIE['tema'] ?? 'claro';
$estilos = ($tema_actual === 'oscuro') 
    ? 'background:#222; color:#eee;' 
    : 'background:#fff; color:#222;';
?>
<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8"><title>Cookies</title></head>
<body style="<?php echo $estilos; ?> padding:20px;">
    <h1>Preferencias con Cookies</h1>
    <p>Tema actual: <strong><?php echo htmlspecialchars($tema_actual); ?></strong></p>
    <form method="POST" action="?accion=guardar">
        <select name="tema">
            <option value="claro">Claro</option>
            <option value="oscuro">Oscuro</option>
        </select>
        <button type="submit">Guardar preferencia</button>
    </form>
    <br><a href="?accion=borrar">Borrar cookie</a>
</body>
</html>
