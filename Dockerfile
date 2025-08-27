FROM python:3.11-slim

WORKDIR /app

# Установка зависимостей для netcat и pip
RUN apt-get update && apt-get install -y netcat-openbsd && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Скопировать wait-for-kafka.sh и сделать исполняемым


CMD ["python", "app/main.py"]
