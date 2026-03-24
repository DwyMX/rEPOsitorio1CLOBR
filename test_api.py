import requests
import json
import time

base_url = 'http://127.0.0.1:5000'

print("=========================================")
print("PRUEBAS DE LA API (SIMULACIÓN DE POSTMAN)")
print("=========================================")

print("\n--- Probando Ejercicio 1 (Promedio) ---")
payload_promedio = {
    "nombre": "Juan",
    "calificaciones": [80, 90, 85, 70]
}
try:
    res = requests.post(f"{base_url}/promedio", json=payload_promedio)
    print("Petición POST a /promedio:")
    print(json.dumps(payload_promedio, indent=2))
    print("\nRespuesta de /promedio:")
    if res.ok:
        print(json.dumps(res.json(), indent=2))
    else:
        print(f"Error {res.status_code}: {res.text}")
except Exception as e:
    print(f"Error conectando a la API: {e}")

print("\n--- Probando Ejercicio 2 (Conversión de Temperatura) ---")
payload_temp = {
    "valor": 30,
    "escala_origen": "C"
}
try:
    res = requests.post(f"{base_url}/convertir-temperatura", json=payload_temp)
    print("Petición POST a /convertir-temperatura:")
    print(json.dumps(payload_temp, indent=2))
    print("\nRespuesta de /convertir-temperatura (Celsius a Fahrenheit):")
    if res.ok:
        print(json.dumps(res.json(), indent=2))
    else:
        print(f"Error {res.status_code}: {res.text}")
        
    payload_temp_f = {
        "valor": 86,
        "escala_origen": "F"
    }
    res2 = requests.post(f"{base_url}/convertir-temperatura", json=payload_temp_f)
    print("\nPetición POST a /convertir-temperatura:")
    print(json.dumps(payload_temp_f, indent=2))
    print("\nRespuesta de /convertir-temperatura (Fahrenheit a Celsius):")
    if res2.ok:
        print(json.dumps(res2.json(), indent=2))
    else:
        print(f"Error {res2.status_code}: {res2.text}")
except Exception as e:
    print(f"Error conectando a la API: {e}")
