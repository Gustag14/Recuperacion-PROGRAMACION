<?php
// Hola Mundo en PHP - primer programa del lado del servidor
echo "¡Hola Mundo desde PHP!";
echo "<br>";

// Variables en PHP
$nombre = "Carlos";
$edad = 25;
$precio = 19.99;
$activo = true;

echo "Nombre: $nombre<br>";
echo "Edad: $edad<br>";
echo "Precio: $precio€<br>";
echo "Activo: " . ($activo ? "Sí" : "No") . "<br>";

// Tipos de datos
echo "<br>Tipos:<br>";
var_dump($nombre);
var_dump($edad);
var_dump($precio);
var_dump($activo);
?>
