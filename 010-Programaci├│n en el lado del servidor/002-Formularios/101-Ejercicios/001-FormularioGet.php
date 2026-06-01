<?php
// Formulario con método GET
$nombre = isset($_GET['nombre']) ? htmlspecialchars($_GET['nombre']) : '';
$edad = isset($_GET['edad']) ? (int)$_GET['edad'] : 0;

if ($nombre && $edad > 0) {
    $categoria = $edad < 18 ? "menor" : ($edad >= 65 ? "senior" : "adulto");
    echo "<h2>Resultado</h2>";
    echo "<p>Hola, <strong>$nombre</strong>!</p>";
    echo "<p>Tienes $edad años. Eres: $categoria</p>";
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Formulario GET</title>
</head>
<body>
    <h1>Formulario con GET</h1>
    <form method="GET" action="">
        <label>Nombre: <input type="text" name="nombre" value="<?php echo $nombre; ?>"></label><br><br>
        <label>Edad: <input type="number" name="edad" value="<?php echo $edad; ?>" min="0" max="120"></label><br><br>
        <button type="submit">Enviar</button>
    </form>
</body>
</html>
