<?php
// Ejercicio final unidad 10 - Aplicación web completa con PHP
session_start();

$pdo = new PDO('sqlite::memory:');
$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

$pdo->exec("
    CREATE TABLE productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        stock INTEGER DEFAULT 0
    )
");

$pdo->exec("
    INSERT INTO productos (nombre, precio, stock) VALUES
    ('Portátil', 799.99, 10),
    ('Ratón', 29.99, 50),
    ('Teclado', 49.99, 30),
    ('Monitor', 249.99, 8),
    ('Webcam', 79.99, 20)
");

$accion = $_GET['accion'] ?? '';
$busqueda = htmlspecialchars($_GET['q'] ?? '');

if ($accion === 'comprar' && isset($_GET['id'])) {
    $id = (int)$_GET['id'];
    $pdo->prepare("UPDATE productos SET stock = stock - 1 WHERE id = ? AND stock > 0")->execute([$id]);
}

$sql = "SELECT * FROM productos WHERE nombre LIKE ? ORDER BY nombre";
$stmt = $pdo->prepare($sql);
$stmt->execute(["%$busqueda%"]);
$productos = $stmt->fetchAll();

$total_stmt = $pdo->query("SELECT SUM(precio * stock) as valor FROM productos");
$valor_total = $total_stmt->fetch()['valor'];
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Tienda Online</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        table { width: 100%; border-collapse: collapse; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background: #4CAF50; color: white; }
        .sin-stock { color: red; }
        form { display: inline; }
    </style>
</head>
<body>
    <h1>🛒 Tienda de Tecnología</h1>
    <form method="GET">
        <input type="text" name="q" value="<?php echo $busqueda; ?>" placeholder="Buscar producto...">
        <button type="submit">Buscar</button>
    </form>
    <p>Valor total del inventario: <strong><?php echo number_format($valor_total, 2); ?>€</strong></p>
    <table>
        <tr><th>ID</th><th>Producto</th><th>Precio</th><th>Stock</th><th>Acción</th></tr>
        <?php foreach ($productos as $p): ?>
        <tr>
            <td><?php echo $p['id']; ?></td>
            <td><?php echo $p['nombre']; ?></td>
            <td><?php echo number_format($p['precio'], 2); ?>€</td>
            <td class="<?php echo $p['stock'] == 0 ? 'sin-stock' : ''; ?>">
                <?php echo $p['stock'] > 0 ? $p['stock'] : 'Agotado'; ?>
            </td>
            <td>
                <?php if ($p['stock'] > 0): ?>
                    <a href="?accion=comprar&id=<?php echo $p['id']; ?>&q=<?php echo $busqueda; ?>">Comprar</a>
                <?php else: ?>
                    —
                <?php endif; ?>
            </td>
        </tr>
        <?php endforeach; ?>
    </table>
</body>
</html>
