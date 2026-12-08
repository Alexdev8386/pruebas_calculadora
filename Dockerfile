FROM python:3.12-slim

WORKDIR /calculadora

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY aplicacion.py .
COPY plantillas ./plantillas
COPY estaticos ./estaticos

EXPOSE 5000

CMD ["python", "aplicacion.py"]
