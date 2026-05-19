# Usamos una imagen ligera oficial de Python
FROM python:3.10-slim

# Evita que Python escriba archivos .pyc en el contenedor y asegura logs en tiempo real
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Establecemos el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiamos los archivos de requisitos e instalamos las dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código del script (incluyendo tu main.py)
COPY . .

# Comando que ejecutará Cloud Run al activarse el Job
CMD ["python", "main.py"]