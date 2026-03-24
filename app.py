from flask import Flask, request, jsonify

app = Flask(__name__)

# Ejercicio 1 (Básico - API de promedio)
@app.route('/promedio', methods=['POST'])
def calcular_promedio():
    datos = request.get_json()
    
    # Validar que los datos existan
    if not datos or 'nombre' not in datos or 'calificaciones' not in datos:
        return jsonify({"error": "Faltan datos requeridos (nombre o calificaciones)"}), 400
        
    nombre = datos['nombre']
    calificaciones = datos['calificaciones']
    
    if not isinstance(calificaciones, list) or len(calificaciones) == 0:
        return jsonify({"error": "Las calificaciones deben ser una lista no vacía"}), 400
        
    promedio = sum(calificaciones) / len(calificaciones)
    
    respuesta = {
        "nombre": nombre,
        "promedio": promedio
    }
    
    return jsonify(respuesta)

# Ejercicio 2 (Básico - API conversor de unidades)
@app.route('/convertir-temperatura', methods=['POST'])
def convertir_temperatura():
    datos = request.get_json()
    
    if not datos or 'valor' not in datos or 'escala_origen' not in datos:
        return jsonify({"error": "Faltan datos requeridos (valor o escala_origen)"}), 400
        
    valor = float(datos['valor'])
    escala_origen = datos['escala_origen'].upper()
    
    if escala_origen == 'C':
        valor_convertido = (valor * 9/5) + 32
        escala_destino = 'F'
    elif escala_origen == 'F':
        valor_convertido = (valor - 32) * 5/9
        escala_destino = 'C'
    else:
        return jsonify({"error": "escala_origen debe ser 'C' o 'F'"}), 400
        
    respuesta = {
        "valor_original": valor,
        "escala_origen": escala_origen,
        "valor_convertido": round(valor_convertido, 2),
        "escala_destino": escala_destino
    }
    
    return jsonify(respuesta)

if __name__ == '__main__':
    app.run(debug=True)
