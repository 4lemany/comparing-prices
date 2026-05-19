# Usamos una versión ligera de Python para que el despliegue sea más rápido
FROM python:3.11-slim

# Creamos la carpeta de trabajo en el contenedor
WORKDIR /app

# Copiamos nuestros archivos locales a la nube
COPY . .

# Instalamos las librerías necesarias
RUN pip install --no-cache-dir -r requirements.txt

# El comando que ejecutará Cloud Run al encenderse
CMD ["python", "main.py"]