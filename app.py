from flask import Flask, jsonify
import datetime

app = Flask(__name__)

inventario_repuestos = [
    {"id": 1, "nombre": "Kit de arrastre Cassandra", "stock": 5},
    {"id": 2, "nombre": "Aceite Mobil 4T", "stock": 12},
    {"id": 3, "nombre": "Pastillas de freno", "stock": 8}
]

@app.route('/')
def index():
    sabotaje = 1 / 0
    return jsonify({
        "status": "Online",
        "mensaje": "Servidor de Fabian Torres configurado exitosamente"
    })

@app.route('/api/registros', methods=['GET'])
def obtener_registros():
    return jsonify({
        "servidor": "Servidor-Torres",
        "fecha_consulta": str(datetime.datetime.now()),
        "repuestos": inventario_repuestos,
        "status": "Funcional"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
