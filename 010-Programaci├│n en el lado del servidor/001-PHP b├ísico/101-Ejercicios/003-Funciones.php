<?php
// Funciones en PHP
function calcularIVA(float $precio, float $iva = 0.21): float {
    return $precio * $iva;
}

function precioFinal(float $precio, float $iva = 0.21): float {
    return $precio * (1 + $iva);
}

function esPrimo(int $n): bool {
    if ($n < 2) return false;
    for ($i = 2; $i <= sqrt($n); $i++) {
        if ($n % $i === 0) return false;
    }
    return true;
}

// Usar las funciones
$precio = 100.0;
echo "Precio: $precio€<br>";
echo "IVA (21%): " . calcularIVA($precio) . "€<br>";
echo "Precio final: " . precioFinal($precio) . "€<br><br>";

echo "Números primos hasta 30: ";
for ($i = 2; $i <= 30; $i++) {
    if (esPrimo($i)) echo "$i ";
}
echo "<br>";
?>
