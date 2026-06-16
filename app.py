from flask import Flask, jsonify, request
import datetime

app = Flask(__name__)

inventario_repuestos = [
    {"id": 1, "nombre": "Kit de arrastre Cassandra", "stock": 5},
    {"id": 2, "nombre": "Aceite Mobil 4T", "stock": 12},
    {"id": 3, "nombre": "Pastillas de freno", "stock": 8}
]

registro_peritajes = []

@app.route('/')
def index():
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


@app.route('/api/peritajes', methods=['GET', 'POST'])
def gestionar_peritajes():
    if request.method == 'GET':
        return jsonify(registro_peritajes), 200

    if request.method == 'POST':
        datos_vehiculo = request.get_json()
        
        nuevo_id = len(registro_peritajes) + 1
        datos_vehiculo['id'] = nuevo_id
        datos_vehiculo['fecha_ingreso'] = str(datetime.datetime.now())
        registro_peritajes.append(datos_vehiculo)
        
        return jsonify({
            "mensaje": "Vehículo registrado exitosamente para peritaje",
            "vehiculo": datos_vehiculo
        }), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
