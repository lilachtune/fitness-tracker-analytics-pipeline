import pymysql
import random
import time
import os
from datetime import datetime, timedelta
from typing import Dict, Tuple

# Конфигурация БД из переменных окружения
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'mysql'),
    'port': int(os.getenv('DB_PORT', 3306)),
    'user': os.getenv('DB_USER', 'fitness_user'),
    'password': os.getenv('DB_PASSWORD', 'fitness_pass'),
    'database': os.getenv('DB_NAME', 'fitness_tracker'),
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

# Типы активности и их характеристики
ACTIVITY_PROFILES = {
    'Бег': {
        'speed_range': (8.0, 15.0),  # км/ч
        'hr_range': (130, 180),  # пульс
        'cal_per_min': (10, 15),  # калорий в минуту
        'steps_per_min': (150, 180)
    },
    'Ходьба': {
        'speed_range': (4.0, 6.5),
        'hr_range': (90, 120),
        'cal_per_min': (4, 7),
        'steps_per_min': (100, 130)
    },
    'Велосипед': {
        'speed_range': (15.0, 30.0),
        'hr_range': (110, 160),
        'cal_per_min': (8, 12),
        'steps_per_min': (0, 0)  # при езде на велосипеде шагов нет
    },
    'Плавание': {
        'speed_range': (2.0, 4.0),
        'hr_range': (120, 160),
        'cal_per_min': (9, 14),
        'steps_per_min': (0, 0)
    },
    'Йога': {
        'speed_range': (0.5, 1.5),
        'hr_range': (70, 100),
        'cal_per_min': (3, 5),
        'steps_per_min': (10, 30)
    },
    'Тренажерный зал': {
        'speed_range': (1.0, 3.0),
        'hr_range': (100, 150),
        'cal_per_min': (6, 10),
        'steps_per_min': (20, 50)
    },
    'Пеший туризм': {
        'speed_range': (3.0, 5.0),
        'hr_range': (100, 140),
        'cal_per_min': (6, 9),
        'steps_per_min': (90, 120)
    }
}


def wait_for_db():
    """Ожидание готовности базы данных"""
    max_retries = 30
    retry_interval = 2
    
    for attempt in range(max_retries):
        try:
            connection = pymysql.connect(**DB_CONFIG)
            connection.close()
            print("✓ База данных доступна!")
            return True
        except pymysql.Error as e:
            print(f"⏳ Попытка {attempt + 1}/{max_retries}: БД недоступна ({e})")
            time.sleep(retry_interval)
    
    raise Exception("Не удалось подключиться к базе данных")


def get_user_ids(connection) -> list:
    """Получение списка ID пользователей"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT user_id FROM users")
        return [row['user_id'] for row in cursor.fetchall()]


def generate_activity_data(user_id: int) -> Dict:
    """Генерация реалистичных данных активности"""
    
    # Выбор типа активности с весами (некоторые активности популярнее)
    activity_weights = {
        'Ходьба': 30,
        'Бег': 20,
        'Велосипед': 15,
        'Тренажерный зал': 15,
        'Пеший туризм': 10,
        'Плавание': 5,
        'Йога': 5
    }
    
    activity_type = random.choices(
        list(activity_weights.keys()),
        weights=list(activity_weights.values())
    )[0]
    
    profile = ACTIVITY_PROFILES[activity_type]
    
    # Продолжительность активности (5-120 минут)
    duration = random.randint(5, 120)
    
    # Генерация характеристик на основе профиля активности
    avg_speed = round(random.uniform(*profile['speed_range']), 2)
    heart_rate = random.randint(*profile['hr_range'])
    cal_per_min = random.uniform(*profile['cal_per_min'])
    steps_per_min = random.randint(*profile['steps_per_min'])
    
    # Расчет итоговых показателей
    distance = round((avg_speed * duration) / 60, 2)  # км
    calories = round(cal_per_min * duration, 2)
    steps = steps_per_min * duration
    
    # Активные минуты в зоне (когда пульс выше 100)
    active_zone_minutes = duration if heart_rate > 100 else random.randint(0, duration // 2)
    
    return {
        'user_id': user_id,
        'steps': steps,
        'heart_rate': heart_rate,
        'calories_burned': calories,
        'distance_km': distance,
        'activity_type': activity_type,
        'duration_minutes': duration,
        'avg_speed_kmh': avg_speed if avg_speed > 0 else None,
        'active_zone_minutes': active_zone_minutes
    }


def insert_activity(connection, data: Dict):
    """Вставка данных активности в БД"""
    query = """
        INSERT INTO fitness_activity 
        (user_id, steps, heart_rate, calories_burned, distance_km, 
         activity_type, duration_minutes, avg_speed_kmh, active_zone_minutes)
        VALUES 
        (%(user_id)s, %(steps)s, %(heart_rate)s, %(calories_burned)s, 
         %(distance_km)s, %(activity_type)s, %(duration_minutes)s, 
         %(avg_speed_kmh)s, %(active_zone_minutes)s)
    """
    
    with connection.cursor() as cursor:
        cursor.execute(query, data)
    connection.commit()


def main():
    """Основной цикл генерации данных"""
    print("🏃 Запуск генератора данных фитнес-трекера...")
    
    # Ожидание готовности БД
    wait_for_db()
    
    # Подключение к БД
    connection = pymysql.connect(**DB_CONFIG)
    print("✓ Подключение к БД установлено")
    
    try:
        # Получение списка пользователей
        user_ids = get_user_ids(connection)
        print(f"✓ Найдено пользователей: {len(user_ids)}")
        
        if not user_ids:
            raise Exception("В базе нет пользователей!")
        
        record_count = 0
        print("\n📊 Начинаю генерацию данных (интервал: 1 секунда)...\n")
        
        while True:
            # Случайный выбор пользователя
            user_id = random.choice(user_ids)
            
            # Генерация данных
            activity_data = generate_activity_data(user_id)
            
            # Вставка в БД
            insert_activity(connection, activity_data)
            
            record_count += 1
            
            # Логирование каждые 10 записей
            if record_count % 10 == 0:
                print(f"✓ Сгенерировано записей: {record_count}")
                print(f"  Последняя: Пользователь {user_id}, {activity_data['activity_type']}, "
                      f"{activity_data['duration_minutes']} мин, "
                      f"{activity_data['calories_burned']} ккал")
            
            # Пауза 1 секунда
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n⏹ Остановка генератора...")
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        raise
    finally:
        connection.close()
        print(f"✓ Всего сгенерировано записей: {record_count}")
        print("✓ Соединение с БД закрыто")


if __name__ == '__main__':
    main()