from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "¡Hola desde Docker! Este es mi Trabajo Practico para desarrollo S32"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
