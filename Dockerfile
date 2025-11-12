FROM python:3.12-slim

WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Копируем зависимости
COPY pyproject.toml .

# Устанавливаем зависимости напрямую через pip
RUN pip install --no-cache-dir \
    django==5.2.8 \
    djangorestframework==3.15.2 \
    psycopg2-binary==2.9.11 \
    python-dotenv==1.0.0

# Копируем код приложения
COPY . .

EXPOSE 8000

CMD ["sh", "-c", "sleep 5 && python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
