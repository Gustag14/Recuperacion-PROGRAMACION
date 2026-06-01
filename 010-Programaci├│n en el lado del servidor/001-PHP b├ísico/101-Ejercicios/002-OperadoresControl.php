<?php
// Operadores y estructuras de control en PHP
$nota = 7.5;

if ($nota >= 9) {
    $calificacion = "Sobresaliente";
} elseif ($nota >= 7) {
    $calificacion = "Notable";
} elseif ($nota >= 5) {
    $calificacion = "Aprobado";
} else {
    $calificacion = "Suspenso";
}

echo "Nota: $nota → $calificacion<br><br>";

// Bucle for
echo "Tabla del 3:<br>";
for ($i = 1; $i <= 10; $i++) {
    echo "3 x $i = " . (3 * $i) . "<br>";
}

// Bucle foreach con array
$frutas = ["manzana", "naranja", "plátano"];
echo "<br>Frutas:<br>";
foreach ($frutas as $indice => $fruta) {
    echo "$indice: $fruta<br>";
}
?>
