import random, time
# Synthetic data only; not a substitute for calibrated measurements.
while True:
    print({"mq135_raw": random.randint(900, 1800), "pm25_ug_m3": round(max(0, random.gauss(12,5)),1), "temperature_c": round(random.gauss(28,1.2),1), "humidity_percent": round(random.gauss(60,4),1)})
    time.sleep(2)
