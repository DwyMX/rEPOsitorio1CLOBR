# API de Cálculo de Promedio y Conversor de Temperaturas

Este proyecto es una API sencilla desarrollada en Python con Flask. Contiene dos endpoints principales basados en los ejercicios solicitados:
1. **Ejercicio 1**: Calcula el promedio de una lista de calificaciones para un estudiante.
2. **Ejercicio 2**: Convierte una temperatura entre grados Celsius y Fahrenheit.

## Requisitos Previos

- Python 3.x instalado en el sistema.
- Entorno virtual (recomendado).

## Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone <url-de-tu-repositorio>
   cd api_promedio
   ```

2. **Crear y activar un entorno virtual:**
   - En Windows:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - En Linux/Mac:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
   *Nota: Si prefieres instalar Flask manualmente, simplemente ejecuta:*
   `pip install flask`

4. **Ejecutar la aplicación:**
   ```bash
   python app.py
   ```
   El servidor se iniciará en `http://127.0.0.1:5000`.

---

## Probar la API (Endpoints)

Puedes probar esta API utilizando herramientas como **Postman**, **Insomnia**, o mediante el script `test_api.py` incluido en este repositorio.

### Endpoint 1: Calcular Promedio (`/promedio`)
- **Método**: `POST`
- **URL**: `http://127.0.0.1:5000/promedio`
- **Body -> JSON:**
  ```json
  {
      "nombre": "Juan",
      "calificaciones": [80, 90, 85, 70]
  }
  ```
- **Resultado Esperado (Respuesta):**
  ```json
  {
      "nombre": "Juan",
      "promedio": 81.25
  }
  ```

### Endpoint 2: Convertir Temperatura (`/convertir-temperatura`)
- **Método**: `POST`
- **URL**: `http://127.0.0.1:5000/convertir-temperatura`
- **Body -> JSON (Celsius a Fahrenheit):**
  ```json
  {
      "valor": 30,
      "escala_origen": "C"
  }
  ```
- **Resultado Esperado:**
  ```json
  {
      "escala_destino": "F",
      "escala_origen": "C",
      "valor_convertido": 86.0,
      "valor_original": 30.0
  }
  ```

- **Body -> JSON (Fahrenheit a Celsius):**
  ```json
  {
      "valor": 86,
      "escala_origen": "F"
  }
  ```
- **Resultado Esperado:**
  ```json
  {
      "escala_destino": "C",
      "escala_origen": "F",
      "valor_convertido": 30.0,
      "valor_original": 86.0
  }
  ```

## Capturas de Postman
> **Instrucciones para la entrega final:**
> Toma capturas de pantalla de la petición en Postman y la respuesta recibida, y agrégalas aquí en formato imagen (ej. `![Prueba 1](ruta_imagen.png)`), o agrégalas a una carpeta `screens/` dentro del repositorio para tu entrega escolar.
