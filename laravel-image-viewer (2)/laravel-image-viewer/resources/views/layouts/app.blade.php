<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Image Dataset</title>

    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet"
        crossorigin="anonymous">
    <style>
        body {
            background-color: #eaf8fa;
        }

        .month-card {
            background-color: #b7e4c7;
            border: none;
            text-align: center;
            color: black;
            font-weight: bold;
            border-radius: 10px;
            padding: 15px;
        }

        .month-card:hover {
            background-color: #95d5b2;
            cursor: pointer;
        }
    </style>
</head>

<body>
    <div class="container mt-5">
        @yield('content')
    </div>

    <!-- Bootstrap Bundle JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"
        crossorigin="anonymous">
    </script>
</body>

</html>
