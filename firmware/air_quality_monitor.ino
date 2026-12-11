#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_BME280.h>

constexpr int MQ135_PIN = 34; // ADC1: safe to use with Wi-Fi on classic ESP32.
constexpr int PM_RX = 16;
constexpr int PM_TX = 17;
HardwareSerial pmSerial(2);
Adafruit_BME280 bme;

void setup() {
  Serial.begin(115200);
  analogReadResolution(12);
  Wire.begin(21, 22);
  if (!bme.begin(0x76)) {
    Serial.println("BME280 not found: check I2C wiring/address");
  }
  pmSerial.begin(9600, SERIAL_8N1, PM_RX, PM_TX);
  Serial.println("Air-quality monitor ready; MQ135 is trend-only");
}
void loop() {
  int mqRaw = analogRead(MQ135_PIN);
  float t = bme.readTemperature();
  float rh = bme.readHumidity();
  float p = bme.readPressure() / 100.0F;
  Serial.printf("mq135_raw=%d temp=%.1fC rh=%.1f%% pressure=%.1fhPa\n", mqRaw, t, rh, p);
  // PM sensor UART parser is deliberately a separate lab task.
  // Do not label MQ135 raw ADC as ppm or CO2 without calibration and validation.
  while (pmSerial.available()) {
    Serial.write(pmSerial.read()); // Raw bytes for protocol inspection in first lab.
  }
  delay(2000);
}
