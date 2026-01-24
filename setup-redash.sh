#!/bin/bash

echo "Настройка Redash..."

# Остановка текущих контейнеров
echo "Остановка контейнеров..."
docker-compose down

# Удаление старых данных Redash (если есть проблемы)
echo "Очистка старых данных Redash..."
docker volume rm mini-data-collection-and-analysis-system-fitness-tracker_postgres_data 2>/dev/null || true

# Запуск контейнеров
echo "Запуск контейнеров..."
docker-compose up -d postgres redis mysql

# Ожидание готовности PostgreSQL
echo "Ожидание готовности PostgreSQL..."
sleep 10

# Создание таблиц Redash
echo "Инициализация базы данных Redash..."
docker-compose run --rm redash_server create_db

# Запуск всех сервисов
echo "Запуск всех сервисов..."
docker-compose up -d

echo ""
echo "Готово!"
echo ""
echo "Откройте браузер: http://localhost:5000"
echo "При первом входе создайте аккаунт администратора"
echo ""