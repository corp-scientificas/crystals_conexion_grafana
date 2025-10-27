FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
	PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY middleware/app.py ./app.py
ENV OPCUA_ENDPOINT="opc.tcp://opcua-server:4840" \
	OPCUA_NODE_ID="ns=2;s=Numero.Valor" \
	LISTEN_CHANNEL="numero_evento"
CMD ["python", "app.py"]
