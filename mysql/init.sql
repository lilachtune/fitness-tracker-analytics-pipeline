-- Создаём пользователя
CREATE USER IF NOT EXISTS 'fitness_user'@'%' IDENTIFIED WITH mysql_native_password BY 'fitness_pass';
GRANT ALL PRIVILEGES ON fitness_tracker.* TO 'fitness_user'@'%';
GRANT SELECT, INSERT, UPDATE, DELETE ON fitness_tracker.* TO 'fitness_user'@'%';
FLUSH PRIVILEGES;

-- Создание базы данных 
CREATE DATABASE IF NOT EXISTS fitness_tracker CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE fitness_tracker;

-- Таблица с данными активности фитнес-трекера
CREATE TABLE IF NOT EXISTS fitness_activity (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    steps INT NOT NULL COMMENT 'Количество шагов',
    heart_rate INT NOT NULL COMMENT 'Пульс (уд/мин)',
    calories_burned DECIMAL(6,2) NOT NULL COMMENT 'Сожженные калории',
    distance_km DECIMAL(5,2) NOT NULL COMMENT 'Расстояние (км)',
    activity_type VARCHAR(50) NOT NULL COMMENT 'Тип активности',
    duration_minutes INT NOT NULL COMMENT 'Длительность (мин)',
    avg_speed_kmh DECIMAL(4,2) COMMENT 'Средняя скорость (км/ч)',
    active_zone_minutes INT DEFAULT 0 COMMENT 'Минуты в активной зоне',
    INDEX idx_timestamp (timestamp),
    INDEX idx_user_id (user_id),
    INDEX idx_activity_type (activity_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Таблица пользователей
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL COMMENT 'Имя пользователя',
    age INT NOT NULL COMMENT 'Возраст',
    gender ENUM('М', 'Ж') NOT NULL COMMENT 'Пол',
    weight_kg DECIMAL(5,2) NOT NULL COMMENT 'Вес (кг)',
    height_cm INT NOT NULL COMMENT 'Рост (см)',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Вставка тестовых пользователей
INSERT INTO users (username, age, gender, weight_kg, height_cm) VALUES
('Алексей Бегунов', 28, 'М', 75.5, 178),
('Мария Фитнес', 32, 'Ж', 62.0, 165),
('Иван Велосипедов', 35, 'М', 82.3, 182),
('Елена Йогина', 26, 'Ж', 58.5, 170),
('Михаил Пловцов', 30, 'М', 78.0, 175),
('Анна Прогулкина', 29, 'Ж', 65.0, 168),
('Дмитрий Качков', 33, 'М', 85.0, 180),
('Ольга Туристова', 27, 'Ж', 60.0, 163)
ON DUPLICATE KEY UPDATE username=username;