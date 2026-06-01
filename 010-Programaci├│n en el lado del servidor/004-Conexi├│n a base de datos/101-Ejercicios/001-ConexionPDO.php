<?php
// Conexión a base de datos SQLite con PDO
try {
    $pdo = new PDO('sqlite::memory:');
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
    $pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

    // Crear tabla
    $pdo->exec("
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE,
            activo INTEGER DEFAULT 1
        )
    ");

    // Insertar con prepared statements (previene SQL injection)
    $stmt = $pdo->prepare("INSERT INTO usuarios (nombre, email) VALUES (?, ?)");
    $usuarios = [
        ["Ana García", "ana@email.com"],
        ["Luis López", "luis@email.com"],
        ["María Ruiz", "maria@email.com"],
    ];
    foreach ($usuarios as $u) {
        $stmt->execute($u);
    }

    // Consultar
    $resultado = $pdo->query("SELECT * FROM usuarios ORDER BY nombre");
    echo "<h2>Usuarios registrados</h2>";
    echo "<table border='1' cellpadding='5'>";
    echo "<tr><th>ID</th><th>Nombre</th><th>Email</th></tr>";
    foreach ($resultado as $fila) {
        echo "<tr><td>{$fila['id']}</td><td>{$fila['nombre']}</td><td>{$fila['email']}</td></tr>";
    }
    echo "</table>";

} catch (PDOException $e) {
    echo "Error de base de datos: " . $e->getMessage();
}
?>
