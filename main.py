from flask import Flask
import random
import string 

app = Flask(__name__)

facts_list = [
    "Más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.",
    "El 60% de las personas responden mensajes de trabajo apenas 15 minutos después de salir del trabajo.",
    "Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma.",
    "La adicción tecnológica genera estrés cuando no hay cobertura de red."
]

@app.route("/")
def home():
    return """
        <h1>flask</h1>
        <p>FLASKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK</p>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f0f0f0;
                text-align: center;
                padding: 50px;
            }
            h1 {
                color: #333;
            }
            p {
                color: #666;
                font-size: 1.2em;
            }
            a { 
                color: #007bff;
                text-decoration: none;
            }
        </style>
        <a href="/random_fact">¡Ver un dato aleatorio!</a>
        <ul>
            <li><a href="/hola">Ver un dato aleatorio</a></li>
            <li><a href="/password">CONTRASE</a></li>
        </ul>
    """

@app.route("/random_fact")
def facts():
    dato = random.choice(facts_list)
    
    # Construimos la respuesta sumando pedazos de texto (Strings)
    parte_superior = "<h1>Dato Interesante</h1><p style='font-size: 1.2em;'>"
    estilo = "<style>body { font-family: Arial, sans-serif; background-color: #f0f0f0; text-align: center; padding: 50px; } h1 { color: #333; } p { color: #666; font-size: 1.2em; } a { color: #007bff; text-decoration: none; }</style>"
    parte_inferior = "</p><br><a href='/'>Volver al inicio</a> o <a href='/random_fact'>Ver otro dato</a>"
    
    return parte_superior + dato + estilo + parte_inferior
@app.route("/hola")
def HOLA():
    dato = random.choice(facts_list)
    return "<h1>Hola</h1><p>" + "</p><a href='/'>Volver</a>"

# --- NUEVA RUTA: GENERADOR DE CONTRASEÑAS ---
@app.route("/password")
def generate_pass():
    # Definimos los caracteres posibles
    caracteres = string.ascii_letters + string.digits + string.punctuation
    
    # Generamos una contraseña de 12 caracteres al azar
    nueva_contrasena = ""
    for i in range(12):
        nueva_contrasena += random.choice(caracteres)
    
    return """
        <h1>Generador de Seguridad</h1>
        <p>Tu contraseña sugerida es: <strong>""" + nueva_contrasena + """</strong></p>
        <p><i>¡Úsala para proteger tus cuentas de la dependencia digital!</i></p>
        <br>
        <a href="/password">Generar otra</a> | <a href="/">Volver al inicio</a>
    """

if __name__ == "__main__":
    app.run(debug=True)
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    