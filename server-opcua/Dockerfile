FROM python:3.11-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
RUN pip install --no-cache-dir opcua==0.98.13 psycopg2-binary
COPY server.py /app/server.py
EXPOSE 4840
# Healthcheck: consider healthy when TCP 4840 accepts connections
HEALTHCHECK --interval=3s --timeout=1s --retries=10 --start-period=2s CMD python -c "import socket,sys; s=socket.socket(); s.settimeout(1); s.connect(('127.0.0.1',4840)); print('ok')"
CMD ["python", "-u", "server.py"]
