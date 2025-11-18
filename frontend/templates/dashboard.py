<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>labSpark Dashboard</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container mt-4">
  <h1>labSpark Dashboard</h1>
  <table class="table table-striped">
    <thead>
      <tr>
        <th>Name</th><th>CPU</th><th>RAM</th><th>Disk</th><th>IP</th><th>Notes</th>
      </tr>
    </thead>
    <tbody id="vm-table">
      <!-- Populate via backend API -->
    </tbody>
  </table>
</div>
</body>
</html>
