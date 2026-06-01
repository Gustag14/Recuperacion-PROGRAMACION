<?php
// CRUD completo en PHP con PDO y SQLite
session_start();

$pdo = new PDO('sqlite:tareas.db');
$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);
$pdo->exec("CREATE TABLE IF NOT EXISTS tareas (id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT NOT NULL, hecho INTEGER DEFAULT 0)");

$accion = $_POST['accion'] ?? $_GET['accion'] ?? '';

if ($accion === 'crear' && !empty($_POST['titulo'])) {
    $stmt = $pdo->prepare("INSERT INTO tareas (titulo) VALUES (?)");
    $stmt->execute([htmlspecialchars(trim($_POST['titulo']))]);
}
if ($accion === 'completar' && isset($_GET['id'])) {
    $stmt = $pdo->prepare("UPDATE tareas SET hecho = 1 - hecho WHERE id = ?");
    $stmt->execute([(int)$_GET['id']]);
}
if ($accion === 'eliminar' && isset($_GET['id'])) {
    $pdo->prepare("DELETE FROM tareas WHERE id = ?")->execute([(int)$_GET['id']]);
}

$tareas = $pdo->query("SELECT * FROM tareas ORDER BY id DESC")->fetchAll();
?>
<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8"><title>Gestor de Tareas</title></head>
<body>
    <h1>Gestor de Tareas</h1>
    <form method="POST">
        <input type="hidden" name="accion" value="crear">
        <input type="text" name="titulo" placeholder="Nueva tarea..." required>
        <button type="submit">Añadir</button>
    </form>
    <ul>
    <?php foreach ($tareas as $t): ?>
        <li style="<?php echo $t['hecho'] ? 'text-decoration:line-through;color:gray;' : ''; ?>">
            <?php echo $t['titulo']; ?>
            <a href="?accion=completar&id=<?php echo $t['id']; ?>">[<?php echo $t['hecho'] ? 'Deshacer' : 'Completar'; ?>]</a>
            <a href="?accion=eliminar&id=<?php echo $t['id']; ?>" onclick="return confirm('¿Eliminar?')">[Borrar]</a>
        </li>
    <?php endforeach; ?>
    </ul>
</body>
</html>
<?php
// Limpiar archivo de prueba
if (file_exists('tareas.db')) @unlink('tareas.db');
?>
