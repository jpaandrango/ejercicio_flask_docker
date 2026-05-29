# app.py
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hola Mundo Flask</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, Helvetica, sans-serif;
        }

        body {
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #4f46e5, #9333ea);
            overflow: hidden;
        }

        .card {
            background: rgba(255, 255, 255, 0.12);
            backdrop-filter: blur(12px);
            padding: 50px;
            border-radius: 24px;
            text-align: center;
            color: white;
            box-shadow: 0 8px 30px rgba(0,0,0,0.25);
            animation: fadeIn 1s ease;
        }

        h1 {
            font-size: 3rem;
            margin-bottom: 15px;
        }

        p {
            font-size: 1.2rem;
            opacity: 0.9;
        }

        .btn {
            margin-top: 25px;
            display: inline-block;
            padding: 12px 24px;
            border-radius: 12px;
            background: white;
            color: #4f46e5;
            text-decoration: none;
            font-weight: bold;
            transition: 0.3s ease;
        }

        .btn:hover {
            transform: scale(1.05);
            background: #f3f4f6;
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .circle {
            position: absolute;
            border-radius: 50%;
            background: rgba(255,255,255,0.08);
            animation: float 12s infinite ease-in-out;
        }

        .circle:nth-child(1) {
            width: 220px;
            height: 220px;
            top: -50px;
            left: -50px;
        }

        .circle:nth-child(2) {
            width: 300px;
            height: 300px;
            bottom: -100px;
            right: -100px;
            animation-duration: 18s;
        }

        @keyframes float {
            0%, 100% {
                transform: translateY(0px);
            }
            50% {
                transform: translateY(-25px);
            }
        }
    </style>
</head>
<body>

    <div class="circle"></div>
    <div class="circle"></div>

    <div class="card">
        <h1>🚀 Hola Mundo</h1>
        <p>Tu aplicación Flask está funcionando correctamente.</p>

        <a class="btn" href="https://flask.palletsprojects.com/" target="_blank">
            Documentación Flask
        </a>
    </div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True, port=5000)