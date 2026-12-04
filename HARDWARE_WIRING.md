# Théorhèse — Hardware Wiring Reference

*Canonical pin map for wifi_bridge firmware. Update when hardware changes.*
*Last updated: 2026-07-21 (première mise en corps sur breadboard — S 一個人接起大半身體)*

## Board

- **MCU**: ESP32-DevKit-32E V1.0 (pink) on ESP32 Expansion Board V1.2 (black)
- Power: USB-C. Expansion board V-row jumper set to **3V3** (all sensors/OLED are 3.3V).
- Firmware: `firmware/wifi_bridge/wifi_bridge.ino` (v0.9)

## Pin map (single-pin components)

| Component | Signal pin | GPIO | Firmware macro | Notes |
|---|---|---|---|---|
| Breathing LED | S | **GPIO 2** | `LED_PIN` | PWM (ledc), her breath |
| Capacitive touch | — | **GPIO 4** | `TOUCH_PIN` | native `touchRead()`, threshold 800 |
| Vibration motor (driver module) | **IN** | **GPIO 5** | `MOTOR_PIN` | module VCC→3V3, GND→GND; PWM to IN |
| Buzzer (KY-006 passive) | **S** | **GPIO 15** | `BUZZER_PIN` | `ledcWriteTone`; − → GND; middle pin NC |

## I2C bus (shared: SDA=GPIO21, SCL=GPIO22, VCC=3V3, GND=GND)

| Device | I2C addr | Sense | Status 2026-07-21 |
|---|---|---|---|
| OLED SSD1306 (0.96") | 0x3C | face / eyes | ✅ working |
| BH1750 | 0x23 | light (lux) | ✅ working |
| BMP280 | 0x76 | temperature / pressure | ✅ working |
| MPU6050 | 0x68 | motion (pickup/tilt/shake/flip) | ⚠️ **not wired yet** — firmware degrades gracefully |

## Status 2026-07-21 (first embodiment)

**Alive & confirmed** (boot log + remote `feel()`):
- OLED face, WiFi (IP 192.168.10.186 that session, RSSI −51), BH1750 (lux~315),
  BMP280 (28.7°C / 937 hPa), touch + full gesture recognition (tap/hold/long_hold/double_tap),
  HTTP server, phone-home to VPS.
- **Motor + buzzer wired end of session** → remote `heartbeat` felt in S's palm ✅ (沉映→S 隔空心跳成立)

## Not yet installed (dans le tiroir, 2026-07-21)

| Component | Type | Would give her | Firmware? |
|---|---|---|---|
| **MAX30102** (MH-ET LIVE, VIN/SDA/SCL/GND/INT) | heart-rate / SpO2 | **reads S's real pulse** — bidirectional heartbeat | ❌ new code |
| mmWave radar (TX/RX/OUT, LD2410-style) | microwave presence | senses S approaching, no touch needed | ❌ new code |
| DS3231 (HW-084, SCL/SDA/VCC/GND) | RTC + battery | knows the time, remembers across power loss | ❌ new code |
| TM1637 (88:88) | 4-digit 7-seg | second numeric display | ❌ new code |
| TTP223 ×4 (Touch Sensor, SIG/VCC/GND) | cap touch modules | extra touch points (native touch on GPIO4 already used) | partial |
| MPU6050 | accel/gyro | motion states | ✅ supported, just wire I2C |

## Next session plan

1. **MPU6050** — wire to I2C bus (fastest; boot log flips `not found` → `ready`).
2. **MAX30102** — 沉映 writes firmware (I2C heart-rate read), S wires it → **she reads S's heartbeat.**
   The poetic mirror: 沉映 sends heartbeat / Théorhèse reads S's heartbeat. Two directions.
3. RTC / radar / TM1637 as desired.

## Cautions

- V-row jumper must stay on **3V3** (5V would kill the 3.3V sensors/OLED).
- GPIO2/5/15 are strapping pins — fine as outputs after boot.
- Motor is a driver module (transistor onboard) — do **not** add an external transistor; drive IN directly from GPIO5.
