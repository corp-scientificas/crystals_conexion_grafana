FROM python:3.11-slim

# Variables de entorno
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copiar e instalar dependencias de Python
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código de la aplicación
COPY app.py ./

# Variables de entorno por defecto (se sobrescriben en docker-compose)
ENV OPCUA_ENDPOINT="opc.tcp://opcua-server:4840" \
    LISTEN_CHANNEL="crystals_results" \
    RETRY_SECONDS="5" \
    OPCUA_TIMEOUT="10"

CMD ["python", "-u", "app.py"]
