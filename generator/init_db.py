import pymysql
import os
import time

# Конфигурация БД
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'mysql'),
    'port': int(os.getenv('DB_PORT', 3306)),
    'user': os.getenv('DB_USER', 'fitness_user'),
    'password': os.getenv('DB_PASSWORD', 'fitness_pass'),
    'database': os.getenv('DB_NAME', 'fitness_tracker'),
    'charset': 'utf8mb4'
}


def wait_and_init():
    """Ожидание и инициализация БД"""
    print("Ожидание готовности БД...")
    
    for i in range(30):
        try:
            connection = pymysql.connect(**DB_CONFIG)
            print("✓ БД готова к работе")
            connection.close()
            return
        except pymysql.Error as e:
            print(f"Попытка {i+1}/30: {e}")
            time.sleep(2)
    
    raise Exception("Не удалось подключиться к БД")


if __name__ == '__main__':
    wait_and_init()