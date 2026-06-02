from flask import Flask, render_template, request
import requests
import time
import random

app = Flask(__name__)

# REPLACE WITH YOUR REAL API KEY
API_KEY = '5e6c99d07df5a59ec56be4b05f06deef'

CITIES = {
    "Delhi": (28.7041, 77.1025),
    "Mumbai": (19.0760, 72.8777),
    "Bangalore": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Kolkata": (22.5726, 88.3639),
    "Hyderabad": (17.3850, 78.4867),
    "Ahmedabad": (23.0225, 72.5714),
    "Pune": (18.5204, 73.8567),
    "Jaipur": (26.9124, 75.7873),
    "Lucknow": (26.8467, 80.9462),
    "Kanpur": (26.4499, 80.3319),
    "Patna": (25.5941, 85.1376),
    "Ghaziabad": (28.6692, 77.4538),
    "Noida": (28.5355, 77.3910),
    "Gurugram": (28.4595, 77.0266),
    "Chandigarh": (30.7333, 76.7794),
    "Byrnihat": (25.9000, 91.8700),
    "Hajipur": (25.6926, 85.2084),
    "Faridabad": (28.4089, 77.3178),
    "Meerut": (28.9845, 77.7064),
    "Agra": (27.1767, 78.0081),
    "Varanasi": (25.3176, 82.9739),
    "Visakhapatnam": (17.6868, 83.2185),
    "Indore": (22.7196, 75.8577),
    "Surat": (21.1702, 72.8311),
    "Bhopal": (23.2599, 77.4126),
    "Coimbatore": (11.0168, 76.9558),
    "Shillong": (25.5689, 91.8831),
    "Hobart": (-42.8821, 147.3272),
"LPU_Punjab": (31.2533614, 75.7035391),


}

BASE_URL = 'http://api.openweathermap.org/data/2.5/air_pollution'

def get_lat_lon(city):
    return CITIES.get(city, CITIES["Delhi"])

def calculate_aqi(pm25):
    breakpoints = [
        (0, 12.0, 0, 50),
        (12.1, 35.4, 51, 100),
        (35.5, 55.4, 101, 150),
        (55.5, 150.4, 151, 200),
        (150.5, 250.4, 201, 300),
        (250.5, 350.4, 301, 400),
        (350.5, 500.4, 401, 500)
    ]
    for low, high, aqi_low, aqi_high in breakpoints:
        if low <= pm25 <= high:
            return round(((aqi_high - aqi_low) / (high - low)) * (pm25 - low) + aqi_low)
    return 500

def get_current_data(lat, lon):
    url = f'{BASE_URL}?lat={lat}&lon={lon}&appid={API_KEY}'
    resp = requests.get(url)
    if resp.status_code == 200 and resp.json().get('list'):
        item = resp.json()['list'][0]
        item['calculated_aqi'] = calculate_aqi(item['components']['pm2_5'])
        return item
    return None

def get_forecast_data(lat, lon):
    url = f'{BASE_URL}/forecast?lat={lat}&lon={lon}&appid={API_KEY}'
    resp = requests.get(url)
    if resp.status_code == 200 and resp.json().get('list'):
        for item in resp.json()['list']:
            item['calculated_aqi'] = calculate_aqi(item['components']['pm2_5'])
        return resp.json()['list']
    return []

def get_historical_data(lat, lon, days=30):
    end = int(time.time())
    start = end - (days * 86400)
    url = f'{BASE_URL}/history?lat={lat}&lon={lon}&start={start}&end={end}&appid={API_KEY}'
    resp = requests.get(url)
    if resp.status_code == 200 and resp.json().get('list'):
        for item in resp.json()['list']:
            item['calculated_aqi'] = calculate_aqi(item['components']['pm2_5'])
        return resp.json()['list']
    return []

def get_predictions(lat, lon, days=7):
    historical = get_historical_data(lat, lon, days=30)
    
    if not historical or len(historical) < 5:
        base = 180
        return [round(max(50, min(450, base + random.uniform(-60, 60)))) for _ in range(days)]
    
    daily = {}
    for item in historical:
        date = time.strftime('%Y-%m-%d', time.localtime(item['dt']))
        aqi = item.get('calculated_aqi', item.get('main', {}).get('aqi', 3) * 100)
        daily.setdefault(date, []).append(aqi)
    
    series = [sum(vals)/len(vals) for _, vals in sorted(daily.items())][-15:]
    
    if len(series) > 1:
        trend = (series[-1] - series[0]) / (len(series) - 1)
    else:
        trend = 0
    
    last_aqi = series[-1]
    predictions = []
    
    for i in range(days):
        pred = last_aqi + (trend * (i + 1)) + random.uniform(-30, 30)
        pred = max(50, min(500, round(pred)))
        predictions.append(pred)
    
    return predictions

@app.route('/')
def current():
    city = request.args.get('city', 'Delhi')
    lat, lon = get_lat_lon(city)
    current = get_current_data(lat, lon)
    return render_template('current.html',
                           selected_city=city,
                           cities=sorted(CITIES.keys()),
                           current=current)

@app.route('/forecast')
def forecast():
    city = request.args.get('city', 'Delhi')
    lat, lon = get_lat_lon(city)
    forecast = get_forecast_data(lat, lon)
    return render_template('forecast.html',
                           selected_city=city,
                           cities=sorted(CITIES.keys()),
                           forecast=forecast)

@app.route('/historical')
def historical():
    city = request.args.get('city', 'Delhi')
    lat, lon = get_lat_lon(city)
    historical = get_historical_data(lat, lon)
    return render_template('historical.html',
                           selected_city=city,
                           cities=sorted(CITIES.keys()),
                           historical=historical)

@app.route('/predictions')
def predictions():
    city = request.args.get('city', 'Delhi')
    lat, lon = get_lat_lon(city)
    preds = get_predictions(lat, lon)
    return render_template('predictions.html',
                           selected_city=city,
                           cities=sorted(CITIES.keys()),
                           predictions=preds)

if __name__ == '__main__':
    app.run(debug=True, port=8000)