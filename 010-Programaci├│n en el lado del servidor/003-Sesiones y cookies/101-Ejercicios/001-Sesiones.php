<?php
// Manejo de sesiones en PHP
session_start();

$accion = $_GET['accion'] ?? '';

if ($accion === 'login' && isset($_POST['usuario'])) {
    $usuario = htmlspecialchars($_POST['usuario']);
    $_SESSION['usuario'] = $usuario;
    $_SESSION['inicio'] = date('H:i:s');
    echo "<p>Sesión iniciada para: <strong>$usuario</strong></p>";
}

if ($accion === 'logout') {
    session_destroy();
    echo "<p>Sesión cerrada.</p>";
}
?>
<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8"><title>Sesiones</title></head>
<body>
    <h1>Manejo de Sesiones</h1>
    <?php if (isset($_SESSION['usuario'])): ?>
        <p>Bienvenido, <strong><?php echo $_SESSION['usuario']; ?></strong></p>
        <p>Sesión iniciada a las: <?php echo $_SESSION['inicio']; ?></p>
        <a href="?accion=logout">Cerrar sesión</a>
    <?php else: ?>
        <form method="POST" action="?accion=login">
            <label>Usuario: <input type="text" name="usuario" required></label>
            <button type="submit">Iniciar sesión</button>
        </form>
    <?php endif; ?>
</body>
</html>
