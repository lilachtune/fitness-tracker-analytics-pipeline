# Fitness Tracker Data Collection and Analysis Pipeline

**An end-to-end system** for generating, storing, and visualizing fitness tracker activity data.

## 📋 Project Overview

The system simulates a fitness tracker collecting physical activity metrics from users. Data is generated automatically, persisted in MySQL, and visualized in interactive Redash dashboards.

### Key Features

- 🔄 **Automated Data Generation** — Python script generates realistic workout records every second
- 💾 **MySQL Storage** — all data is stored in a relational database with indexed tables
- 📊 **Redash Visualization** — interactive dashboards with charts, counters, and tables
- 🐳 **Docker Compose** — the entire stack launches with a single command
- 👥 **Multi-User Simulation** — generates activity records for 8 test users

---

### Supported Activity Types

The system supports 7 physical activity profiles, each with realistic physiological parameters:

- 🏃 **Running (`Бег`)** — high intensity, heart rate 130–180 bpm, 10–15 kcal/min
- 🚶 **Walking (`Ходьба`)** — low intensity, heart rate 90–120 bpm, 4–7 kcal/min
- 🚴 **Cycling (`Велосипед`)** — medium intensity, speed 15–30 km/h
- 🏊 **Swimming (`Плавание`)** — medium intensity, heart rate 120–160 bpm
- 🧘 **Yoga (`Йога`)** — low intensity, heart rate 70–100 bpm
- 💪 **Gym (`Тренажерный зал`)** — medium intensity, 6–10 kcal/min
- 🥾 **Hiking (`Пеший туризм`)** — medium intensity, speed 3–5 km/h

---

## 🏗️ System Architecture

```
┌─────────────────┐
│  Generator      │ ──▶ Generates activity records
│  (Python)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│      MySQL      │ ──▶ Stores fitness activity data
│                 │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│      Redash     │ ──▶ Visualizes metrics & dashboards
│                 │
└─────────────────┘
```

## 📁 Project Structure

```
fitness-tracker-analytics-pipeline/
├── docker-compose.yml               # Service orchestration
├── .gitignore                       # Git ignore rules
├── setup-redash.sh                  # Initial Redash DB setup script
├── README.md                        # Documentation
├── queries-sreenshot-1.png          # Redash dashboard screenshot (part 1)
├── queries-sreenshot-2.png          # Redash dashboard screenshot (part 2)
├── video-demonstration-of-working.mp4 # Working demo video
│
├── generator/                       # Data generator service
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── generator.py                 # Main data generation loop
│   └── init_db.py                   # DB initialization helper
│
├── mysql/                           # MySQL initialization
│   └── init.sql                     # Schema and seed users
│
└── redash/                          # Redash queries
    └── queries.md                   # SQL queries for visualizations
```

---

### Components

1. **Generator** — Python script generating workout events
2. **MySQL** — primary relational storage for activity logs
3. **PostgreSQL** — metadata database for Redash
4. **Redis** — cache and task queue for Redash
5. **Redash** — BI & visualization platform (`server` + `scheduler` + `worker`)

## 📊 Data Schema

### `fitness_activity` Table

| Field                 | Type         | Description                 |
| --------------------- | ------------ | --------------------------- |
| `id`                  | BIGINT       | Unique record identifier    |
| `user_id`             | INT          | User ID                     |
| `timestamp`           | DATETIME     | Event timestamp             |
| `steps`               | INT          | Step count                  |
| `heart_rate`          | INT          | Heart rate (bpm)            |
| `calories_burned`     | DECIMAL(6,2) | Burned calories             |
| `distance_km`         | DECIMAL(5,2) | Distance covered (km)       |
| `activity_type`       | VARCHAR(50)  | Activity type               |
| `duration_minutes`    | INT          | Workout duration (minutes)  |
| `avg_speed_kmh`       | DECIMAL(4,2) | Average speed (km/h)        |
| `active_zone_minutes` | INT          | Minutes in active HR zone   |

---

### `users` Table

Contains 8 test users with profile attributes:

- Username
- Age, gender
- Weight, height

## 🚀 Quick Start

### Prerequisites

- Docker >= 20.10
- Docker Compose >= 2.0
- Git

### Installation & Launch

```bash
# 1. Clone the repository
git clone https://github.com/lilachtune/fitness-tracker-analytics-pipeline
cd fitness-tracker-analytics-pipeline

# 2. Start all services
docker-compose up -d

# 3. Wait for services to initialize (~20 sec)
docker-compose logs -f generator
```

### Verification

```bash
# View generator logs
docker-compose logs -f generator

# Check total rows in MySQL
docker exec -it fitness_mysql mysql -u fitness_user -pfitness_pass fitness_tracker \
  -e "SELECT COUNT(*) as total_records FROM fitness_activity;"

# View latest records
docker exec -it fitness_mysql mysql -u fitness_user -pfitness_pass fitness_tracker \
  -e "SELECT * FROM fitness_activity ORDER BY timestamp DESC LIMIT 5;"
```

## 📈 Working with Redash

### Initial Sign-In

1. Open your browser at **http://localhost:5000**
2. Sign in (or create the initial admin account on first launch):
   - **Email:** `admin@gmail.com`
   - **Password:** `admin123`

### Configuring the MySQL Data Source

1. Go to **Settings** → **Data Sources**
2. Click **New Data Source**
3. Select **MySQL**
4. Fill in the connection parameters:
   ```
   Name: Fitness Tracker MySQL
   Host: mysql
   Port: 3306
   User: fitness_user
   Password: fitness_pass
   Database: fitness_tracker
   ```
5. Click **Save** and **Test Connection**

### Creating Visualizations

Ready-to-use SQL queries are available in `redash/queries.md`:

1. **Overall Activity Summary** — aggregated metrics table
2. **Activity Type Distribution** — pie chart
3. **Calories Over Time** — area chart
4. **Top Users** — bar chart
5. **KPI Counters** — total sessions, calories, distance (km), average heart rate, and steps

## 📸 Screenshots

### Redash Dashboard — Part 1

![Redash Dashboard 1](queries-sreenshot-1.png)
_Interactive dashboard visualizing user activity metrics_

### Redash Dashboard — Part 2

![Redash Dashboard 2](queries-sreenshot-2.png)
_Interactive dashboard visualizing user activity metrics_

## 🔧 System Management

### Stop Services

```bash
docker-compose down
```

### Full Data Reset

```bash
# Remove containers and volumes
docker-compose down -v

# Restart from scratch
docker-compose up -d
```

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f generator
docker-compose logs -f mysql
docker-compose logs -f redash_server
```

### Adjusting Generation Rate

Edit `generator/generator.py` to change the sleep interval:

```python
# Instead of time.sleep(1), use:
time.sleep(0.5)  # 2 records/sec
time.sleep(2)    # 1 record every 2 sec
```

## 🎯 Implementation Highlights

### Realistic Data Generation

The generator produces **domain-coherent records** rather than uniform random numbers:

- Each activity type has its own physiological profile
- Speed, heart rate, and calorie burn depend on the selected activity
- Steps are set to zero for cycling and swimming
- Workout durations range from 5 to 120 minutes
- Common activities (walking, running) appear with higher probability

### Performance & Reliability

- **Database indexes** on `timestamp`, `user_id`, and `activity_type`
- **Healthchecks** ensuring ordered startup across MySQL, PostgreSQL, Redis, and Redash
- **Persistent Docker volumes** for database storage
- **Multi-worker Redash setup** with dedicated scheduler and Celery workers

## 🆘 Troubleshooting

### Redash fails to start

```bash
docker-compose down
docker volume rm mini-data-collection-and-analysis-system-fitness-tracker_postgres_data
bash setup-redash.sh
```

### MySQL is unavailable

```bash
docker-compose ps
docker-compose restart mysql
```

### No data in the database

```bash
docker-compose logs generator
docker-compose ps generator
```
