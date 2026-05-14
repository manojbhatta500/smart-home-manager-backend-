# 🛡️ Smart Home Guard: IoT Monitoring & Alert System

A robust, real-time smart home monitoring backend built with **Python**, **FastAPI**, and **MQTT**. This system processes environmental data (Temperature, Humidity, Gas) from distributed IoT sensors, performs real-time threat analysis, and persists aggregated historical data for long-term monitoring.

---

## 🚀 The Architecture: "The Railway Track"
The system is designed as a linear processing pipeline to ensure data integrity and immediate response to emergencies:

1.  **Ingestion:** Data arrives via MQTT from distributed sensors (e.g., ESP32 or Wokwi simulations).
2.  **Analysis:** Each packet is instantly checked for "Critical" or "Warning" thresholds, such as Gas > 2000ppm or Temp > 50°C.
3.  **Emergency Response:** If a threat is detected, the `AlertSystem` publishes an immediate command back to the MQTT broker to trigger hardware alarms/buzzers (e.g., `ALARM_ON`, `BEEP_SHORT`).
4.  **Aggregation:** To optimize database performance, data is held in a sliding window queue. Once the limit (10 readings) is reached, the system calculates the average and saves a single "state" entry to **PostgreSQL**.

---

## 🛠️ Tech Stack
* **Language:** Python 3.11+
* **Framework:** FastAPI (REST API)
* **Communication:** MQTT (Paho-MQTT) for low-latency IoT messaging[cite: 1].
* **Database:** PostgreSQL with SQLAlchemy ORM[cite: 1].
* **Validation:** Pydantic (Strict data typing)[cite: 1].
* **Deployment:** Docker & Docker Compose (Optimized for Oracle Cloud/VPS)[cite: 1].

---

## ⚙️ Key Features
* **Real-time Alerting:** Immediate MQTT feedback loop for hazardous conditions[cite: 1].
* **Intelligent Smoothing:** Reduces database write operations and "noise" by storing time-windowed averages[cite: 1].
* **Threaded Ingestion:** An asynchronous MQTT listener runs in a background thread, ensuring the API remains responsive[cite: 1].
* **Secure Configuration:** Protected configuration endpoints using API Key header validation[cite: 1].
* **Cloud Ready:** Fully containerized with Docker, featuring volume persistence for database reliability[cite: 1].

---

## 📂 Project Structure
- `main.py`: Entry point; handles FastAPI routing and background MQTT thread initialization[cite: 1].
- `sss.py` (Smart Sensor System): The core logic engine managing the data queue and "Accountant" averaging logic[cite: 1].
- `alertsystem.py`: The security layer; handles threshold analysis and emergency command execution[cite: 1].
- `db_models.py` & `db.py`: Database schema definitions and SQLAlchemy session management[cite: 1].
- `data_type.py`: Pydantic models ensuring data consistency across the backend and sensors[cite: 1].

---

## 🚥 Getting Started

### 1. Environment Setup
Create a `.env` file in the root directory:
```env
MQTT_SERVER=your_broker_address
MQTT_PORT=1883
MQTT_USER=your_user
MQTT_PASSWORD=your_password
TOPIC=home/sensors
ALERT_TOPIC=home/alerts
API_KEY=your_secure_api_key




💡 Engineering Philosophy
This project demonstrates the ability to bridge the gap between embedded hardware and scalable cloud infrastructure. By implementing a "Railway Track" logic, the system prioritizes safety (immediate alerts) without sacrificing data quality (smoothed historical logs). It showcases expertise in asynchronous programming, containerization, and clean architectural patterns