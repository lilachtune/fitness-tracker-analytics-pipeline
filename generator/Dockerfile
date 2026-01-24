FROM python:3.11-slim

WORKDIR /app

# Установка зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копирование скриптов
COPY generator.py .
COPY init_db.py .

# Запуск генератора
CMD ["python", "-u", "generator.py"]