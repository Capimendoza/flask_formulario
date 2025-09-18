from flask import Flask, request, render_template_string

app = Flask(__name__)

# Plantilla HTML sencilla
form_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Formulario</title>
</head>
<body>
    <h2>Ingresa tu nombre completo</h2>
    <form method="POST">
        <input type="text" name="nombre" placeholder="Nombre completo" required>
        <button type="submit">Enviar</button>
    </form>
    {% if nombre %}
        <h3>Bienvenido, {{ nombre }} 🎉</h3>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    nombre = None
    if request.method == "POST":
        nombre = request.form.get("nombre")
    return render_template_string(form_html, nombre=nombre)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

