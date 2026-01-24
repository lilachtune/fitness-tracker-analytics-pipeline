# запросы для Redash Dashboard

## 1. Общая статистика активности (Таблица)

SELECT
activity*type AS 'Тип активности',
COUNT(*) AS 'Количество сессий',
ROUND(AVG(duration*minutes), 1) AS 'Средняя длительность (мин)',
ROUND(SUM(calories_burned), 0) AS 'Всего калорий',
ROUND(SUM(distance_km), 2) AS 'Всего км',
ROUND(AVG(heart_rate), 0) AS 'Средний пульс'
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR)
GROUP BY activity_type
ORDER BY COUNT(*) DESC;

---

## 2. Распределение типов активности (Круговая диаграмма)

SELECT
activity_type,
COUNT(\*) AS count
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR)
GROUP BY activity_type
ORDER BY count DESC;

---

## 3. Калории по времени (Площадной график)

SELECT
DATE_FORMAT(timestamp, '%H:%i') AS time,
SUM(calories_burned) AS calories
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 2 HOUR)
GROUP BY DATE_FORMAT(timestamp, '%H:%i')
ORDER BY time;

---

## 4. Топ пользователей по активности (Столбчатая диаграмма)

SELECT
u.username,
COUNT(fa.id) AS sessions
FROM fitness_activity fa
JOIN users u ON fa.user_id = u.user_id
WHERE fa.timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR)
GROUP BY u.username
ORDER BY sessions DESC;

---

## 5. Общая статистика (Счетчики)

### 5a. Всего сессий

SELECT COUNT(\*) AS value
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR);

### 5b. Всего калорий

SELECT ROUND(SUM(calories_burned), 0) AS value
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR);

### 5c. Всего километров

SELECT ROUND(SUM(distance_km), 2) AS value
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR);

### 5d. Средний пульс

SELECT ROUND(AVG(heart_rate), 0) AS value
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR);

### 5e. Всего шагов

SELECT SUM(steps) AS value
FROM fitness_activity
WHERE timestamp >= DATE_SUB(NOW(), INTERVAL 1 HOUR);

---
