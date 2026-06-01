<?php
// Formulario con método POST
$mensaje = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $nombre = htmlspecialchars(trim($_POST['nombre'] ?? ''));
    $email = filter_var($_POST['email'] ?? '', FILTER_SANITIZE_EMAIL);
    $asunto = htmlspecialchars(trim($_POST['asunto'] ?? ''));
    $texto = htmlspecialchars(trim($_POST['texto'] ?? ''));

    if ($nombre && $email && $asunto && $texto) {
        $mensaje = "<p style='color:green'>Formulario recibido de: <strong>$nombre</strong> ($email)</p>";
    } else {
        $mensaje = "<p style='color:red'>Rellena todos los campos.</p>";
    }
}
?>
<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8"><title>Formulario Contacto</title></head>
<body>
    <h1>Formulario de Contacto</h1>
    <?php echo $mensaje; ?>
    <form method="POST">
        <label>Nombre: <input type="text" name="nombre" required></label><br><br>
        <label>Email: <input type="email" name="email" required></label><br><br>
        <label>Asunto: <input type="text" name="asunto" required></label><br><br>
        <label>Mensaje:<br><textarea name="texto" rows="5" cols="40" required></textarea></label><br><br>
        <button type="submit">Enviar</button>
    </form>
</body>
</html>
