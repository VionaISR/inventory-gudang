FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y postgresql-client

COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --default-timeout=100 --retries=10 --no-cache-dir -r requirements.txt

# Copy semua isi dari folder app (kecuali wait-for-postgres.sh)
COPY app/ .

# Salin shell script secara eksplisit
COPY app/wait-for-postgres.sh .
RUN chmod +x wait-for-postgres.sh

RUN mkdir -p static/uploads

CMD ["sh", "wait-for-postgres.sh"]
