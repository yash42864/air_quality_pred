# 🌍 Air Quality Monitoring & Prediction System

A comprehensive web-based Air Quality Monitoring and Prediction platform built using **Flask**, **Python**, and the **OpenWeatherMap Air Pollution API**. The system provides real-time air quality data, historical pollution trends, AQI forecasting, and health recommendations for major Indian cities.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-green.svg)
![API](https://img.shields.io/badge/API-OpenWeatherMap-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🚀 Features

### 🌤 Real-Time Air Quality Monitoring

* Live AQI data for major Indian cities
* PM2.5, PM10, NO₂, SO₂, CO, and O₃ measurements
* Custom AQI calculation based on PM2.5 concentration
* Interactive city selection

### 📈 Air Quality Forecasting

* Multi-day air quality forecasts
* Future pollution trend visualization
* Predicted AQI levels for upcoming days

### 📊 Historical Analysis

* Access historical pollution records
* Analyze long-term air quality trends
* Compare pollution patterns over time

### 🤖 AQI Prediction System

* Trend-based AQI prediction model
* Historical data analysis
* Future AQI estimation for up to 7 days

### 💡 Health Recommendations

* AQI-based health suggestions
* Pollution awareness guidance
* Outdoor activity recommendations

---

## 🏗 Project Architecture

```text
User
 │
 ▼
Flask Web Application
 │
 ├── Current AQI Module
 ├── Forecast Module
 ├── Historical Analysis Module
 ├── Prediction Engine
 └── Recommendation System
 │
 ▼
OpenWeatherMap Air Pollution API
 │
 ▼
AQI Processing & Visualization
```

---

## 📂 Project Structure

```text
air_quality_pred/
│
├── app.py
├── ml_model.py
├── requirements.txt
│
├── static/
│   └── css/
│       ├── style.css
│       ├── js/
│       │   └── script.js
│       └── images/
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── current.html
│   ├── forecast.html
│   ├── historical.html
│   ├── predictions.html
│   └── recommendations.html
│
└── README.md
```

---

## 🌎 Supported Cities

The application currently supports:

* Delhi
* Mumbai
* Bangalore
* Chennai
* Kolkata
* Hyderabad
* Ahmedabad
* Pune
* Jaipur
* Lucknow
* Chandigarh
* Gurugram
* Noida
* Ghaziabad
* Patna
* Surat
* Bhopal
* Indore
* Varanasi
* Visakhapatnam
* Shillong
* LPU Punjab
* And more...

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yash42864/air_quality_pred.git
cd air_quality_pred
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Configuration

Get a free API key from:

https://openweathermap.org/api

Replace the API key inside `app.py`:

```python
API_KEY = "YOUR_API_KEY"
```

---

## ▶️ Running the Application

```bash
python app.py
```

The application will start on:

```text
http://127.0.0.1:8000
```

Open your browser and visit:

```text
http://localhost:8000
```

---

## 📊 AQI Calculation

The project uses PM2.5 concentration to calculate Air Quality Index using standard AQI breakpoint methodology.

| AQI Range | Category                       |
| --------- | ------------------------------ |
| 0 - 50    | Good                           |
| 51 - 100  | Moderate                       |
| 101 - 150 | Unhealthy for Sensitive Groups |
| 151 - 200 | Unhealthy                      |
| 201 - 300 | Very Unhealthy                 |
| 301 - 500 | Hazardous                      |

---

## 🤖 Prediction Methodology

The prediction engine:

1. Collects historical AQI records.
2. Aggregates daily AQI averages.
3. Detects pollution trends.
4. Applies trend analysis.
5. Generates AQI forecasts for future days.
6. Introduces controlled variation for realistic predictions.


---

## 🛠 Technologies Used

* Python
* Flask
* HTML5
* CSS3
* JavaScript
* OpenWeatherMap API
* REST APIs

---

## 🔮 Future Enhancements

* Machine Learning based AQI prediction
* LSTM Deep Learning Forecasting
* Interactive Charts using Plotly
* User Authentication
* Real-time Alerts & Notifications
* Mobile Responsive Dashboard
* Deployment on AWS / Render / Railway
* Google Maps Integration

---

## 👨‍💻 Author

### Yash Kumar

GitHub:
https://github.com/yash42864

---

## ⭐ Support

If you found this project useful:

* ⭐ Star the repository
* 🍴 Fork the project
* 🛠 Contribute improvements

---

## 📜 License

This project is developed for educational and research purposes.

MIT License © Yash Kumar
