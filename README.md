# ESP32 Air Quality Monitoring Station

Build a classroom air-quality node using MQ-135, a PM2.5 sensor and BME280 with local serial telemetry and an optional dashboard.

**Difficulty:** Intermediate  
**Estimated build time:** 4–6 hours

## 1. What you will learn
- Read a real-world sensor using ESP32 GPIO / ADC / digital interfaces.
- Understand sensor limitations and calibration.
- Build a low-voltage embedded control or monitoring node.
- Organise firmware and Python mock data in a reproducible project.
- Diagnose wiring, power and communication faults.

## 2. Prerequisites
- Basic C/C++ and Python; basic electronics and serial communication.
- Windows, macOS or Linux computer with USB port.
- Arduino IDE 2.x or PlatformIO; Python 3.10+.
- Optional: Wi-Fi access for future telemetry integration.

## 3. Parts required
| Component | Quantity | Purpose | Approx. cost (INR) | Where to buy |
|---|---:|---|---:|---|
| ESP32 DevKit V1 | 1 | Wi-Fi controller | ₹450–700 | [Add local supplier link](#) |
| MQ-135 module | 1 | Broad gas-response / air-quality trend sensor | ₹120–250 | [Add local supplier link](#) |
| PMS5003 or PMSA003I PM sensor | 1 | Optical particulate matter readings | ₹900–1,800 | [Add local supplier link](#) |
| BME280 breakout (3.3 V I2C) | 1 | Temperature, humidity and pressure | ₹250–500 | [Add local supplier link](#) |
| Logic-level interface / divider as required | 1 | Protect ESP32 inputs from 5 V signals | ₹50–150 | [Add local supplier link](#) |
| Jumper wires and breadboard | 1 set | Connections | ₹100–200 | [Add local supplier link](#) |

Costs are indicative India-market estimates, not quotations. Check exact board and breakout variants before purchase.

## 4. Introduction / theory
The MQ-135 is a heated metal-oxide gas sensor. Its resistance changes in response to several gases and environmental conditions; it is not a calibrated CO₂ meter and cannot identify individual gases reliably. A laser-scattering PM sensor such as PMS5003 estimates particulate concentrations and reports them over UART. The BME280 measures temperature, humidity and barometric pressure over I²C. Treat this as an educational trend monitor, not a certified safety instrument.

### Concept diagram
```mermaid
flowchart LR
 MQ[MQ135 trend sensor] --> ESP[ESP32]
 PM[PMS5003 PM sensor] --> ESP
 BME[BME280 environmental sensor] --> ESP
 ESP --> Serial[Serial monitor]
 ESP --> MQTT[Optional MQTT] --> Dashboard[Grafana / Node-RED]
```
**Figure 1.** System block diagram showing the sensing, controller and output path.

## 5. Circuit diagram / wiring sketch and pin table
![Generic ESP32 wiring overview](docs/diagrams/wiring.svg)

**Figure 2.** Generic color-coded wiring overview. This is a generated schematic-style SVG, **not a Fritzing diagram**; actual Fritzing part assets were not used.

| Component Pin | ESP32 GPIO / connection |
|---|---|
| BME280 SDA | GPIO21 |
| BME280 SCL | GPIO22 |
| MQ135 AO | GPIO34 through verified divider if module output exceeds 3.3 V |
| PMS5003 TX | GPIO16 (ESP32 RX2) |
| PMS5003 RX | GPIO17 (ESP32 TX2; optional) |
| All grounds | GND (common low-voltage reference) |

**Safety:** ESP32 GPIO is 3.3 V logic and is not 5 V tolerant. Verify sensor output voltage before connecting. Use a divider or level shifter where needed. Connect grounds for low-voltage signal reference. Do not switch mains loads on a breadboard. For pump projects, use a separately powered, fused, low-voltage DC pump and a correctly rated driver/relay; keep water away from electronics.

Classic ESP32 ADC2 pins can conflict with Wi-Fi; use ADC1 pins such as GPIO34 for analog input. Avoid boot-strapping pins for external circuitry that may force an unintended level during reset. Confirm your exact ESP32 board pinout.

### Data-flow diagram
```mermaid
flowchart TD
 MQ135 --> ADC[ADC sample]
 PMS5003 --> UART[UART frame]
 BME280 --> I2C[I2C sample]
 ADC --> Validate[Validate and timestamp]
 UART --> Validate
 I2C --> Validate
 Validate --> Store[CSV / MQTT / time-series DB]
 Store --> Plot[Dashboard trends]
```
**Figure 3.** Sensor acquisition and telemetry flow.

### Firmware flowchart
```mermaid
flowchart TD
 A([Boot]) --> B[Init I2C, UART, ADC]
 B --> C[Read MQ135 ADC]
 C --> D[Read BME280]
 D --> E[Read / parse PM UART frame]
 E --> F{Frame checksum valid?}
 F -- Yes --> G[Record PM values]
 F -- No --> H[Mark PM data unavailable]
 G --> I[Timestamp and print telemetry]
 H --> I
 I --> C
```
**Figure 4.** Firmware decision and sampling sequence.

## 6. Software setup
1. Install Arduino IDE 2.x or PlatformIO.
2. Install Espressif ESP32 Arduino core **3.0.7** (verify availability and compatibility in Boards Manager).
3. Install libraries: Adafruit BME280 Library 2.2.4; Adafruit Unified Sensor 1.1.15; ESP32 Arduino core 3.0.7. PMS5003 protocol parser should be implemented using the selected sensor datasheet or a vetted library version; this starter sketch outputs raw UART bytes for bring-up.
4. Open `firmware/air_quality_monitor.ino`.
5. Select ESP32 Dev Module, correct COM port and 115200 baud.
6. Upload; open Serial Monitor. PlatformIO configuration is in `firmware/platformio.ini`.

## 7. Step-by-step build procedure
### Step 1 — Prepare the controller
- **Goal:** Confirm ESP32 board and USB cable
- **Action:** Install board package and select ESP32 Dev Module
- **Expected result:** Board appears in IDE
- **Check yourself:** Can you identify 3V3, GND and GPIO labels?

### Step 2 — Wire sensors
- **Goal:** Connect low-voltage sensors using Figure 2
- **Action:** Follow pin table; leave actuator supply disconnected
- **Expected result:** Sensor wiring is complete
- **Check yourself:** Have you checked each module voltage?

### Step 3 — Upload firmware
- **Goal:** Run local sensor firmware
- **Action:** Install listed libraries and upload
- **Expected result:** Serial output appears at 115200 baud
- **Check yourself:** Do raw readings change when sensor conditions change?

### Step 4 — Calibrate and validate
- **Goal:** Set realistic sensor thresholds
- **Action:** Record multiple dry/wet or clean/changed-air samples
- **Expected result:** Values respond plausibly
- **Check yourself:** Have you documented calibration conditions?

### Step 5 — Run mock simulation
- **Goal:** Practice without physical hardware
- **Action:** Run python software/mock_data.py
- **Expected result:** Synthetic telemetry prints every two seconds
- **Check yourself:** Can you distinguish synthetic values from measured data?


## 8. Full code and how it works
The complete starter firmware is in `firmware/`. Open the `.ino` file; it is intentionally kept as a source file rather than duplicated in this README.

### Code walkthrough
- **Pin constants:** Keep GPIO assignments in one place for easy board adaptation.
- **Setup:** Initialise Serial, ADC, sensor bus and safe output state.
- **Sampling:** Read sensors at a fixed interval.
- **Validation / conversion:** Convert raw values only using documented calibration.
- **Output:** Print telemetry; extend with MQTT after local validation.

## 9. Demonstration
Expected serial output is representative only; actual readings depend on calibration and hardware.
```text
mq135_raw=1240 temp=28.4C rh=61.0% pressure=1008.2hPa
```
Dashboard layout suggestion: sensor cards, time-series charts, device health and last-update timestamp. Dashboard integration is an extension; do not assume it is already configured.

![Dashboard screenshot placeholder](images/dashboard-placeholder.png)

### Optional MQTT/device-server sequence
```mermaid
sequenceDiagram
 participant ESP as ESP32
 participant MQTT as MQTT Broker (optional extension)
 participant UI as Node-RED / Grafana bridge
 ESP->>MQTT: Publish sensor JSON
 MQTT-->>UI: Deliver telemetry topic
 UI-->>ESP: Optional configuration command
 ESP->>ESP: Validate config and retain safe sensor mode
```
**Figure 5.** Optional device-to-server message sequence; implement this extension after local sensor testing.

### Optional network/topic topology
```mermaid
flowchart TD
 ESP[ESP32 air node] -->|air/node1/telemetry| Broker[MQTT broker - optional]
 UI[Dashboard / Node-RED] <-->|subscribe| Broker
 Broker --> Store[Time-series storage extension]
```
**Figure 6.** Suggested MQTT topic topology for a future connected version.

## 10. Troubleshooting
| Symptom | Likely cause | Fix |
|---|---|---|
| BME280 not found | Wrong I2C address or wiring | Try address 0x76 or 0x77; run an I2C scanner. |\n| MQ135 reading drifts | Heater warm-up and environmental sensitivity | Allow manufacturer-recommended preheat; use baseline calibration; report raw trend only. |\n| ESP32 ADC saturates | MQ module analog output exceeds 3.3 V | Measure AO with a multimeter and add a correctly calculated divider / buffer. |\n| No PM sensor data | UART RX/TX swapped or wrong baud | Connect sensor TX to ESP32 RX; verify baud and frame format from datasheet. |\n| Values change with USB cable | Ground/noise/supply issue | Use stable regulated supply and short wiring; separate noisy loads. |\n

## 11. Practice exercises
### Easy (3)
- Print MQ135 ADC raw value.
- Display BME280 temperature and humidity.
- Change serial output to CSV.
### Medium (3)
- Write a PMS5003 frame parser.
- Publish readings as MQTT JSON.
- Create a Grafana time-series panel.
### Challenge (3)
- Build a calibration log for MQ135.
- Add rolling median filtering for PM readings.
- Compare sensor data against a reference monitor.
Answer hints are in [`exercises/answer-hints.md`](exercises/answer-hints.md).

## 12. Viva / quiz questions with answers
1. **Q:** What principle does MQ135 use?
   **A:** A heated metal-oxide sensing element whose resistance varies with gas exposure.
2. **Q:** Can MQ135 directly measure CO₂ accurately?
   **A:** No. It is cross-sensitive and requires careful calibration; raw ADC is not ppm.
3. **Q:** What does BME280 measure?
   **A:** Temperature, relative humidity and pressure.
4. **Q:** Which bus does BME280 commonly use?
   **A:** I²C (also SPI on supported breakout boards).
5. **Q:** What does PM2.5 mean?
   **A:** Particles with aerodynamic diameter at or below approximately 2.5 micrometres.
6. **Q:** How does PMS5003 communicate?
   **A:** UART serial frames.
7. **Q:** Why use GPIO34 for MQ135 analog output?
   **A:** It is an ADC1 input-only pin, compatible with Wi-Fi operation on classic ESP32.
8. **Q:** Why check MQ module AO voltage?
   **A:** Some modules run at 5 V and can output voltages above the ESP32 3.3 V input limit.
9. **Q:** Why is MQ135 warm-up needed?
   **A:** Its heated sensing element requires stabilization; initial readings drift.
10. **Q:** Is this station a certified life-safety device?
   **A:** No. It is an educational monitor and must not replace certified alarms or calibrated instruments.

## 13. Extensions / future work
- Add MQTT telemetry and a Node-RED dashboard.
- Store time-series data in InfluxDB and visualise with Grafana.
- Add OTA firmware updates, device identity and secure credentials.
- Add calibration records, fault detection and power optimisation.

## 14. References
- Espressif ESP32 documentation: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/
- Arduino-ESP32 documentation: https://docs.espressif.com/projects/arduino-esp32/en/latest/
- Consult the exact sensor manufacturer's datasheet before wiring.

## 15. License and author
MIT License. See [`LICENSE`](LICENSE).

**Author:** bpn80 — teaching repository for undergraduate EEE/ECE learners.

**Measurement note:** No performance benchmarks are claimed. Record results as **TBD** until measured on identified hardware and calibrated references.
