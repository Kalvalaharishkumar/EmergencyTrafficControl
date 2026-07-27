# AI Emergency Mobility Platform
# 🚑 AI Smart Emergency Mobility Platform

An AI-powered intelligent traffic management system that dynamically controls traffic signals and creates Green Corridors for emergency vehicles using real-time traffic simulation and priority-based decision making.

---

# 📌 Project Overview

Urban traffic congestion causes significant delays for emergency vehicles such as ambulances, fire trucks, and police vehicles. This project provides an intelligent traffic control solution that automatically prioritizes emergency vehicles while optimizing overall traffic flow.

The system continuously simulates traffic conditions, analyzes congestion, calculates AI-based priority scores, and dynamically allocates green signals.

---

# 🎯 Objectives

- Reduce emergency vehicle response time
- Minimize traffic congestion
- Dynamically allocate traffic signals
- Simulate smart city traffic management
- Demonstrate AI-based traffic decision making

---

# 🚀 Features

## 🚦 Live Traffic Simulation

- Four-road junction simulation
- Vehicle generation every cycle
- Congestion monitoring
- Signal countdown timer
- Automatic refresh every 10 seconds

---

## 🤖 AI Decision Engine

The AI calculates a **Dynamic Priority Score** for every road using:

- Vehicle Count
- Congestion Level
- Emergency Vehicle Detection

The road with the highest priority score receives the GREEN signal.

---

## 🚑 Emergency Green Corridor

When an emergency vehicle is detected:

- Emergency vehicle receives highest priority
- Green Corridor activates automatically
- Other signals switch to RED
- Emergency movement is prioritized

---

## 📊 Dashboard

The dashboard includes:

- Live Road Status
- Smart Junction View
- Traffic Analytics
- AI Decision Engine
- Control Center
- Traffic History
- Live Event Log
- System Metrics

---

## 💾 Database

SQLite stores traffic history including:

- Road Name
- Vehicle Count
- Congestion Level
- Signal Status
- Emergency Status
- Timestamp

---

# 🧠 AI Priority Formula

The Dynamic Priority Score is calculated as:

Priority Score =
(Vehicle Count × 0.5)
+
Congestion Weight
+
Emergency Weight

Congestion Weight:

- Low = 10
- Medium = 20
- High = 30
- Very High = 40

Emergency Weight:

- No Emergency = 0
- Emergency Vehicle = 50

The road with the highest score receives the GREEN signal.

---

# 🏗 Project Architecture

```
Traffic Generator
        │
        ▼
Road Simulation
        │
        ▼
AI Decision Engine
        │
        ▼
Priority Score Calculation
        │
        ▼
Signal Controller
        │
        ▼
Green Corridor
        │
        ▼
SQLite Database
        │
        ▼
Streamlit Dashboard
```

---

# 📂 Project Structure

```
AI-Emergency-Mobility-Platform/

│
├── app.py
│
├── requirements.txt
│
├── traffic_system.db
│
├── src
│
│── ai
│     ├── traffic_ai.py
│     ├── predictor.py
│     └── model.py
│
│── dashboard
│     ├── home.py
│     ├── analytics.py
│     ├── live_map.py
│     ├── control_center.py
│     ├── status_panel.py
│     ├── history.py
│     ├── event_log.py
│     └── ai_decision.py
│
│── database
│     └── database.py
│
│── simulation
│     ├── engine.py
│     ├── generator.py
│     ├── road.py
│     ├── vehicle.py
│     └── signal.py
│
│── services
│     ├── signal_controller.py
│     └── green_corridor.py
│
└── utils
      └── helpers.py
```

---

# 🛠 Technologies Used

- Python
- Streamlit
- SQLite
- Plotly
- Object-Oriented Programming (OOP)

---

# ▶ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/AI-Emergency-Mobility-Platform.git
```

Go to the project directory:

```bash
cd AI-Emergency-Mobility-Platform
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

# 💡 Future Enhancements

- Machine Learning Traffic Prediction
- IoT Sensor Integration
- RFID Emergency Vehicle Detection
- Google Maps Integration
- CCTV Camera-Based Traffic Detection
- Multi-Junction Traffic Synchronization
- Cloud Deployment
- Mobile Application

---

# 📈 Project Highlights

- AI-Based Dynamic Traffic Signal Allocation
- Emergency Green Corridor
- Live Traffic Simulation
- Real-Time Dashboard
- SQLite Data Logging
- Event Monitoring
- Analytics Dashboard
- Smart Control Center

---

# 👨‍💻 Developer

**Harish Kumar**

B.Tech – Electrical and Electronics Engineering

Institute of Aeronautical Engineering

Hyderabad, India

---

# 📜 License

This project is developed for educational and placement purposes.

© 2026 Harish Kumar. All Rights Reserved.

--------------------------------------------------------------------------------------------------
cd C:\Users\saddi\OneDrive\Desktop\AI-Emergency-Mobility-Platform
streamlit run app.py
python -m streamlit run app.py(RUNNING COMMANDS)
//////SYSTEM DIAGRAM/////-----------------------------------------------------------------------
                                  🚑 Emergency Vehicle
                                           │
                                           │
                                           ▼
                            +-------------------------------+
                            |   Traffic Simulation Engine   |
                            |-------------------------------|
                            | • Traffic Generator           |
                            | • Road Objects               |
                            | • Vehicle Count              |
                            | • Congestion Detection       |
                            +-------------------------------+
                                           │
                                           ▼
                            +-------------------------------+
                            |     AI Decision Engine        |
                            |-------------------------------|
                            | • Dynamic Priority Score      |
                            | • Emergency Detection         |
                            | • Congestion Analysis         |
                            | • Green Signal Selection      |
                            +-------------------------------+
                                           │
                                           ▼
                            +-------------------------------+
                            |    Signal Controller          |
                            |-------------------------------|
                            | • Green Signal Allocation     |
                            | • Red Signal Control          |
                            | • Green Corridor Activation   |
                            +-------------------------------+
                                           │
                    ┌──────────────────────┴──────────────────────┐
                    │                                             │
                    ▼                                             ▼
      +---------------------------+              +----------------------------+
      |     SQLite Database       |              |   Streamlit Dashboard      |
      |---------------------------|              |----------------------------|
      | • Traffic History         |              | • Home Dashboard           |
      | • Signal Status           |              | • Live Road Status         |
      | • Vehicle Logs            |              | • Smart Junction           |
      | • Emergency Records       |              | • AI Decision Engine       |
      | • Time Stamp              |              | • Analytics               |
      +---------------------------+              | • Event Log               |
                    │                            | • Traffic History         |
                    │                            | • Control Center          |
                    │                            +----------------------------+
                    │                                             │
                    └──────────────────────────────┬──────────────┘
                                                   ▼
                                   👨‍💻 Traffic Control Operator