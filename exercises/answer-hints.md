# Practice exercise answer hints

## 1. Easy — Print MQ135 ADC raw value.
Hint: Use analogRead on GPIO34.

## 2. Easy — Display BME280 temperature and humidity.
Hint: Use readTemperature and readHumidity.

## 3. Easy — Change serial output to CSV.
Hint: Print comma-separated fields with a header.

## 4. Medium — Write a PMS5003 frame parser.
Hint: Check frame header, length and checksum using datasheet.

## 5. Medium — Publish readings as MQTT JSON.
Hint: Use timestamped JSON with sensor units.

## 6. Medium — Create a Grafana time-series panel.
Hint: Store PM2.5, temperature, RH and raw MQ ADC separately.

## 7. Challenge — Build a calibration log for MQ135.
Hint: Record warm-up, ambient conditions and reference instrument readings.

## 8. Challenge — Add rolling median filtering for PM readings.
Hint: Use a fixed-size buffer and median calculation.

## 9. Challenge — Compare sensor data against a reference monitor.
Hint: Report bias, MAE and limits; do not claim certification.
