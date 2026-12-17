# Software and Home Automation — Plan

Owner decision 2026-12-17: add software and home automation. Written 2026-12-17. Status: plan only — nothing downloaded or installed yet.

## 1. Premise
Goal: write basic programs for the homestead — controls, sensors, own-property cameras and automated systems — **fully offline**, from the Dell Inspiron 16 5630 (Windows 11, 16 GB). Nick already uses Arduino IDE, STM32CubeIDE, Node-RED, Python/PyCharm, VS Code and Raspberry Pi. So the gap is not skills but **keeping every installer, board package, library and manual on disk** before the internet goes, plus failsafe rules so automation never becomes the single point of failure for water, food or heat.

Rule for every device: **automation assists, a human-operable manual path always exists, and anything that pumps, heats or switches mains fails OFF.**

## 2. What to download now (while online)
Full list with URLs: `downloads/software_downloads.csv`. Everything goes to `C:\OfflineAI\Installers\Automation\` and onto the 1 TB backup SSD.

| Group | What | Size (source) |
|---|---|---|
| Arduino | Arduino IDE **2.3.10** Windows .exe (also keep the .zip portable) | 151 MB exe / 196 MB zip (GitHub releases page, opened) |
| Arduino | Board packages AVR, ESP32, STM32 + libraries, installed once online, then copy the IDE's data folders to backup | unverified; estimate 2–4 GB |
| Python | Python **3.15.3** latest (3.14.10 amd64 installer = 33.5 MB) + a pip "wheels" folder (pyserial, paho-mqtt, etc.) | 33.5 MB for 3.14.10 (python.org FTP, opened); 3.15.3 size not listed |
| ESP32 native | ESP-IDF **offline** installer (bundles everything, no internet needed). Deprecated from ESP-IDF v6.0 → Espressif Installation Manager (EIM) offline archive | not listed on opened page; estimate 1–2 GB |
| PlatformIO | VS Code extension + platform packages (cache after first build) | unverified; site not approved |
| Raspberry Pi | Raspberry Pi Imager + Raspberry Pi OS 64-bit (Lite and Desktop) images + Home Assistant OS image (RPi 4/5, v18.5) | unverified; raspberrypi.com not approved |
| Node-RED | Node.js LTS installer + Node-RED, plus the `node_modules` of every node used, packed for offline install | unverified; nodered.org/nodejs.org not approved |
| Home Assistant | HA OS for Pi 4/5 (needs ≥2 GB RAM, ≥32 GB A2 microSD; **Ethernet and internet needed during install**) | home-assistant.io page, opened |
| MQTT | Eclipse Mosquitto Windows x64 + Pi package | unverified; mosquitto.org not approved |
| Cameras | Frigate NVR (Docker) — runs on an Intel CPU with OpenVINO, or Pi 5 + Hailo-8L. MotionEye is the lighter fallback | frigate.video page, opened |
| PCB | KiCad (latest stable) | unverified; kicad.org not approved |
| Docs | DevDocs offline (Python, C/C++, JS), Python HTML docs, Arduino reference, ESP-IDF docs (PDF), Raspberry Pi docs, Kiwix ZIMs: electronics.stackexchange (4.0 GB, already in build plan), arduino.stackexchange, raspberrypi.stackexchange, iot.stackexchange, stackoverflow (very large; optional) | ZIM sizes: read in Kiwix |

**Critical catch:** Home Assistant's installer needs internet. Install it, plus every integration and add-on, **now**, on the real Pi, then image the SD card to the SSD. Same for Node-RED nodes and PlatformIO platforms: an install you have not run once online is not an offline install.

Domains not yet approved (logged in `cards/needs_approval.txt`): arduino.cc, raspberrypi.com, nodered.org, nodejs.org, mosquitto.org, kicad.org, espressif.com, platformio.org, devdocs.io, kiwix.org, pypi.org, st.com, meshtastic.org.

## 3. Starter hardware kit
Chosen quantities (not derived — see sweep 2).

| Job | Parts | Failsafe rule |
|---|---|---|
| Water tank level | ESP32 + ultrasonic or pressure level sensor; float switch as independent backup | Float switch hard-wired to alarm even if the ESP32 dies |
| Pump control | ESP32 → relay/contactor driving pump; 3-position **HAND-OFF-AUTO** switch | AUTO only enables; HAND always works without electronics. Low-tank and dry-run cutoff; fails OFF |
| Greenhouse temp | ESP32 + 2 temperature/humidity sensors; vent opener or fan relay | Heater fails OFF; wax-cylinder (non-electric) vent opener as backup |
| Freezer / cellar alarm | ESP32 + probe sensor + buzzer + battery backup | Alarm on high temp **and** on lost heartbeat (silence = alarm) |
| Gate / motion (own property only) | PIR + reed switch on gate; 2–4 PoE/wired cameras to Frigate | No cameras aimed at neighbours or roads; wired, not Wi-Fi (Frigate advises against Wi-Fi cameras) |
| Power monitoring | Current clamp sensor or DC shunt monitor on battery bank | Read-only; never in the path of current to loads |
| Hub | Raspberry Pi 4/5 (≥2 GB) running Mosquitto + Node-RED or Home Assistant; own Wi-Fi access point; LoRa for far sensors | Each sensor node acts safely on its own if the hub dies |

**Hard limits:** 12/24 V DC only unless the electrical cards (H271 wiring and safety, H623 12-volt systems) are done and followed; mains switching only through listed contactors/relay modules in an enclosure, by someone qualified. Cameras only on own property. No weapons or devices meant to injure.

## 4. How the offline AI helps write code
1. **Local model** (LM Studio, qwen3.5-9b already planned) answers "write an ESP32 sketch that reads X and publishes MQTT". A coding-tuned model may do better — candidates to test, not yet chosen.
2. **Offline docs** (DevDocs, Kiwix Stack Exchange, datasheets in AnythingLLM) are used to check the AI's code — the AI can invent function names.
3. **VS Code + local AI**: a VS Code extension can point at LM Studio's local server (`127.0.0.1:1234`). Option, not tested.
4. **Templates**: a `homestead-code/` folder of tested starter programs (one per kit item) so the AI edits known-good code instead of writing from scratch.

## 5. What's next
1. Owner approves the domains in `cards/needs_approval.txt` (one paste-back box).
2. Live walkthrough, one step at a time: Arduino IDE + board packages → Python + wheels → Node-RED + Mosquitto → Pi images → Home Assistant on the real Pi → backup copy to SSD.
3. Build and bench-test the freezer alarm first (cheapest, highest food value), then tank level + pump.
4. Write cards for rows H789–H806 (`planning/automation_rows.psv`).

---
## Sweep 1 — New tests that may be needed
- **Offline install test:** disconnect Wi-Fi, reinstall each tool from `Installers` on a second Windows account/PC; compile and upload one sketch for AVR, ESP32 and STM32.
- **HA/Node-RED cold start with no internet:** reboot hub with the router unplugged; confirm automations still run and nothing hangs waiting for cloud/time servers (no internet = no NTP; add an RTC module?).
- **Failsafe tests per device:** pull power from the controller, the hub and the sensor in turn; pump/heater must go OFF, alarms must sound on lost heartbeat.
- **AI code quality test:** 10 standard tasks, compare local models' code (compiles? runs?) — this is a design of experiment and is worth doing.
- **Power budget test:** measure each node's draw over 24 h on battery.
- **LoRa/Wi-Fi range test** on the actual lot.

## Sweep 2 — Possible inaccuracies
- **Sizes marked "unverified/estimate"** were not read on an opened page (sites not yet approved). Fix: open the official pages after approval.
- **Versions** (Arduino IDE 2.3.10, Python 3.15.3, HA OS 18.5) were current on the stored page copies; newer ones may exist.
- **Node-RED** GitHub wiki page opened is outdated (mentions Node.js 6.x) — use nodered.org once approved.
- **Arduino offline method** (copying the IDE's board/library folders) is from general knowledge, not an opened page — verify by the offline install test.
- **Chosen numbers:** 2 greenhouse sensors, 2–4 cameras, ≥2 GB Pi RAM (HA minimum, not a measured need). Camera count and placement: a site walk decides, not an experiment. Sensor count/position in the greenhouse: a small design of experiment (temperature spread across positions over a week) **would** help. Alarm thresholds (freezer temp, tank low level) must come from the food-safety and water cards, not be picked.
- **Frigate on the laptop:** the Iris Xe GPU could run OpenVINO, but the laptop is not an always-on device; a separate low-power box is assumed.
- **Coding model** suitability on 16 GB is an assumption until tested.
