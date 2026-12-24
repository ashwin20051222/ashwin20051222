<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-banner-light.svg" />
  <img alt="Ashwin S — Engineering Intelligence, From Silicon to Software. Embedded Systems, Edge AI, Linux, and Full-Stack Development." src="assets/hero-banner-dark.svg" width="100%" />
</picture>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/typing-headline-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/typing-headline-light.svg" />
  <img alt="Embedded Systems & Firmware | Edge AI & TinyML | Rust, C & Linux Development | IoT & Intelligent Automation | Building Real-World Engineering Solutions" src="assets/typing-headline-dark.svg" width="760" />
</picture>

<p>
  <a href="#featured-projects"><strong>Featured Projects</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#project-collections"><strong>Project Collections</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#technical-skills"><strong>Technical Skills</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#github-activity"><strong>GitHub Activity</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#connect"><strong>Connect</strong></a>
</p>

<p>
  <a href="https://github.com/ashwin20051222?tab=repositories"><img src="https://img.shields.io/badge/EXPLORE_REPOSITORIES-0F172A?style=flat-square&logo=github&logoColor=22D3EE" alt="Explore Repositories on GitHub" /></a>
  <a href="https://leetcode.com/pKNdn1Mec7"><img src="https://img.shields.io/badge/LEETCODE-0F172A?style=flat-square&logo=leetcode&logoColor=14B8A6" alt="Ashwin S LeetCode Profile" /></a>
  <a href="#featured-projects"><img src="https://img.shields.io/badge/SILICON_TO_SOFTWARE-0891B2?style=flat-square" alt="Focus: Silicon to Software" /></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/section-divider-light.svg" />
  <img alt="" src="assets/section-divider-dark.svg" width="100%" />
</picture>

</div>

<a id="about-me"></a>

## About Me

```text
> whoami
Ashwin S

> domain
Embedded Systems | Artificial Intelligence | Systems Programming | Software Development

> current_focus
Offline AI, Edge Computing, Rust Development, IoT Systems and Intelligent Automation

> interests
Microcontrollers, Linux Internals, Computer Vision, Local LLMs, Robotics, Desktop Applications and Energy Management

> philosophy
Build practical technology. Optimize resources. Solve meaningful problems.
```

Building intelligent, practical systems by connecting embedded hardware, artificial intelligence, systems programming, and modern software development.

I am passionate about developing technology that bridges physical hardware with intelligent software, focusing on real-world problem solving, resource-efficient computing, offline AI, and user-friendly applications. My work spans microcontroller firmware, IoT architecture, machine learning, Linux environments, native desktop applications, and full-stack platforms.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/section-divider-light.svg" />
  <img alt="" src="assets/section-divider-dark.svg" width="100%" />
</picture>
</div>

<a id="featured-projects"></a>

## Featured Projects

| Project | Domain | Core Stack | Primary Highlight |
| :--- | :--- | :--- | :--- |
| [**Thiruvalluvar AI**](https://github.com/ashwin20051222/Raspi-Thiruvalluvar-Ai) | Edge AI & Embedded Linux | Rust, Dioxus, SQLite, ONNX, Raspberry Pi | Pure-Rust offline bilingual AI companion with local speech & semantic search |
| [**NanoMind**](https://github.com/ashwin20051222/NanoMind) | Edge AI Infrastructure | ESP32-S3, Rust, Ollama, Next.js, TypeScript | Local-first AI gateway connecting lean MCU firmware with Ollama & cloud fallback |
| [**Siren Sense**](https://github.com/ashwin20051222/Siren-Sense-TinyML) | TinyML & Embedded Control | TensorFlow Lite, YOLO, ESP32-CAM, STM32, FreeRTOS | Multimodal audio-visual emergency detection with ESP-NOW & traffic preemption |
| [**Drone-Based Bird Detection**](https://github.com/ashwin20051222/Drone-Based-Bird-Detection) | Connected Robotics & Telemetry | ESP32-CAM, STM32, React, Vite, Express | Live MJPEG video bridge, UART telemetry pipeline & web flight dashboard |
| [**ESP32 Local Cloud Server**](https://github.com/ashwin20051222/ESP32-Cloud-Server) | Embedded Systems & Storage | ESP32-WROOM-32, C++, CH376S, Wi-Fi, Web UI | Browser-managed local LAN file server backed by attached FAT32 USB storage |
| [**Hybrid-Lumen**](https://github.com/ashwin20051222/Final-Year-Project-HYBRID-SUPERCAPACITOR-BATTERY-ENERGY-MANAGEMENT) | Energy Management & Simulation | MATLAB, Simulink, GNU Octave, DC-DC Modeling | Hybrid battery–supercapacitor EMS simulation for motion-activated lighting |

---

### 1. Thiruvalluvar AI — Offline Bilingual AI Companion

**Repository:** [`ashwin20051222/Raspi-Thiruvalluvar-Ai`](https://github.com/ashwin20051222/Raspi-Thiruvalluvar-Ai)

A 100% pure-Rust (`v5.2.0`), local-first bilingual educational AI companion built across a 9-crate `#![forbid(unsafe_code)]` workspace for Linux Desktop (`1280×720+`), Raspberry Pi DSI/HDMI touch displays (`1024×600`, `800×480`, `480×320`) in Wayland `cage` kiosk mode, and Android. It delivers all 1,330 Thirukkural couplets with Tamil and English commentaries, SQLite FTS5 + INT8 cosine vector search (`model2vec-rs`), offline bilingual speech recognition (`sherpa-onnx` / `tract-onnx`), Piper VITS text-to-speech, and Silero VAD audio capture (`cpal`).

- **Technologies:** Rust, Dioxus, Raspberry Pi, SQLite, ONNX, offline speech processing, Linux
- **Highlight:** Privacy-focused offline intelligence and deterministic low-latency execution on resource-constrained hardware.
- **Project Family:**
  - [`Raspi-Thiruvalluvar-Ai`](https://github.com/ashwin20051222/Raspi-Thiruvalluvar-Ai) (`v5.2.0`) — Primary multi-target release supporting Raspberry Pi kiosks, Linux desktop, and Android builds.
  - [`Thiruvaluvar-AI`](https://github.com/ashwin20051222/Thiruvaluvar-AI) (`v1.0.0`) — Earlier pure-Rust milestone including Raspberry Pi BCM GPIO17 hardware push-button voice triggering.
  - [`THiruvalluvar-Cloud`](https://github.com/ashwin20051222/THiruvalluvar-Cloud) — Experimental cloud-accelerated edition adding multi-provider API failover (NVIDIA NIM, Gemini, OpenRouter).

<details>
<summary>View Interface Preview</summary>
<p align="center">
  <img src="https://raw.githubusercontent.com/ashwin20051222/Raspi-Thiruvalluvar-Ai/main/docs/playwright_screenshots/home_1280x720.png" alt="Thiruvalluvar AI bilingual home interface running at 1280x720" width="820" />
</p>
</details>

---

### 2. NanoMind — Edge-First AI Assistant

**Repository:** [`ashwin20051222/NanoMind`](https://github.com/ashwin20051222/NanoMind)

A lightweight three-tier AI assistant stack designed around lean edge devices. ESP32-S3 C/CMake firmware handles Wi-Fi connectivity, shared-token authentication, and message transport without hosting heavy models on-chip; a Rust edge gateway server routes inference locally through Ollama with optional cloud fallback; and a Next.js + TypeScript operator dashboard surfaces Overview, Chat, Channels, Instances, Workflow Builder, and Logs over WebSocket and REST APIs.

- **Technologies:** ESP32-S3, Rust, Ollama, Next.js, TypeScript, WebSocket, REST APIs
- **Highlight:** Clean separation between constrained microcontroller transport and local-first gateway inference.

<details>
<summary>View Operator Dashboard Preview</summary>
<p align="center">
  <img src="https://raw.githubusercontent.com/ashwin20051222/NanoMind/main/UI_Look/Screenshot%20From%202026-03-13%2013-48-47.png" alt="NanoMind Next.js operator dashboard overview" width="820" />
</p>
</details>

---

### 3. Siren Sense — TinyML Emergency Vehicle Detection

**Repository:** [`ashwin20051222/Siren-Sense-TinyML`](https://github.com/ashwin20051222/Siren-Sense-TinyML)

A two-stage multimodal emergency vehicle detection pipeline pairing Mel-spectrogram CNN audio classification (quantized INT8 TensorFlow Lite) with ESP32-CAM OV2640 visual ambulance verification (Roboflow YOLO) on a non-blocking FreeRTOS background task. Confirmed alerts are transmitted over MAC-paired ESP-NOW Wi-Fi with `ACK:AMB` retry logic (plus a local GPIO sound-sensor fallback) to a receiver ESP32 wired via UART to an STM32F103RB bare-metal C traffic signal controller and 16×2 LCD.

- **Technologies:** TensorFlow Lite, YOLO, ESP32-CAM, STM32, FreeRTOS, ESP-NOW, embedded C/C++
- **Related Implementations:**
  - [`Adaptive-4-Way-Traffic-Signal-Control-System-with-Machine-Learning-Based-Siren-and-Visual-Detection`](https://github.com/ashwin20051222/Adaptive-4-Way-Traffic-Signal-Control-System-with-Machine-Learning-Based-Siren-and-Visual-Detection) — Direct-GPIO Renesas RA6E2 4-way intersection controller (12 vehicle lamps, 8 pedestrian lamps, 4 pushbuttons) driven over `SCI9` UART (`EMERG`, `LINK`, `PING`) by ESP32-CAM or optional DA16600 Wi-Fi bridge.
  - [`Ai_Sence`](https://github.com/ashwin20051222/Ai_Sence) — Linux desktop multimodal acoustic and vision analyzer built with Python, PySide6 (Qt6), a WebSocket bridge, and a browser traffic simulator.

<details>
<summary>View Model Training Curves</summary>
<p align="center">
  <img src="https://raw.githubusercontent.com/ashwin20051222/Siren-Sense-TinyML/main/models/training_curves.png" alt="Siren Sense TinyML CNN training accuracy and loss curves" width="760" />
</p>
</details>

---

### 4. Drone-Based Bird Detection — Connected Drone Control & Telemetry Platform

**Repository:** [`ashwin20051222/Drone-Based-Bird-Detection`](https://github.com/ashwin20051222/Drone-Based-Bird-Detection)

A connected drone control, video streaming, and telemetry platform built around an ESP32-CAM Wi-Fi SoftAP/Station bridge, an STM32 embedded C control/telemetry communication template, and a React + Vite + Express web controller dashboard supporting keyboard and gamepad input alongside live MJPEG stream proxying.

- **Technologies:** ESP32-CAM, STM32, React, Vite, Express, embedded firmware
- **Implementation Scope:** Earlier bird-detection files are archived under `legacy/`; the current active codebase focuses on the ESP32-CAM video/control bridge, STM32 communication scaffold, and web dashboard rather than active onboard bird-detection inference.

<details>
<summary>View Controller Dashboard Preview</summary>
<p align="center">
  <img src="https://raw.githubusercontent.com/ashwin20051222/Drone-Based-Bird-Detection/main/Images/website-preview.png" alt="Drone controller dashboard preview showing live telemetry and flight controls" width="820" />
</p>
</details>

---

### 5. ESP32 Local Cloud Server

**Repository:** [`ashwin20051222/ESP32-Cloud-Server`](https://github.com/ashwin20051222/ESP32-Cloud-Server)

A compact single-node LAN file server built around an ESP32-WROOM-32 interfaced via SPI to a CH376S USB host/FAT32 controller and externally powered USB storage. It serves a browser-based file manager directly from the microcontroller (`WebServer` + `Ch376msc`), supporting Station/AP Wi-Fi fallback, session authentication, file upload/download, directory creation, and on-disk activity logs.

- **Technologies:** ESP32, embedded C++, Wi-Fi, USB storage (CH376S), web development
- **Highlight:** Delivering practical local storage infrastructure within microcontroller memory and throughput constraints.

<details>
<summary>View Embedded Web UI Preview</summary>
<p align="center">
  <img src="https://raw.githubusercontent.com/ashwin20051222/ESP32-Cloud-Server/main/Output%20image/Dashboard.png" alt="ESP32 Local Cloud Server browser file manager dashboard" width="820" />
</p>
</details>

---

### 6. Hybrid-Lumen — Hybrid Energy Management System

**Repository:** [`ashwin20051222/Final-Year-Project-HYBRID-SUPERCAPACITOR-BATTERY-ENERGY-MANAGEMENT`](https://github.com/ashwin20051222/Final-Year-Project-HYBRID-SUPERCAPACITOR-BATTERY-ENERGY-MANAGEMENT)

An electrical engineering simulation suite comprising 70+ modular MATLAB, Simulink, and GNU Octave functions modeling a Hybrid Supercapacitor–Battery Energy Management System (3S1P Li-ion pack + 6×50 F supercapacitor bank + dual 30 W DC-DC boost converters feeding a 36 V bus and 20 W LED load) with PIR motion and ambient-lux gating plus a state-machine controller that buffers transient current peaks using the supercapacitor.

- **Technologies:** MATLAB, Simulink, GNU Octave, energy management systems, DC-DC converters, embedded control concepts
- **Verification Scope:** Documented metrics and baseline comparisons in this repository reflect MATLAB/GNU Octave simulation models rather than physical hardware bench testing.

<details>
<summary>View System Architecture Diagram</summary>
<p align="center">
  <img src="https://raw.githubusercontent.com/ashwin20051222/Final-Year-Project-HYBRID-SUPERCAPACITOR-BATTERY-ENERGY-MANAGEMENT/main/Images/system_architecture.png" alt="Hybrid-Lumen hybrid supercapacitor and battery system architecture diagram" width="820" />
</p>
</details>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/section-divider-light.svg" />
  <img alt="" src="assets/section-divider-dark.svg" width="100%" />
</picture>
</div>

<a id="project-collections"></a>

## Project Collections

### Artificial Intelligence & Intelligent Systems

| Repository | Description | Technologies |
| :--- | :--- | :--- |
| [**Ai_Sence**](https://github.com/ashwin20051222/Ai_Sence) | Continuous multimodal acoustic and vision analysis with a PySide6 desktop GUI, WebSocket bridge, and 2D/3D traffic simulation app | Python, PySide6 (Qt6), TypeScript, WebSockets |
| [**OpenClaw-Ollama-Local-Embedded-Testing-Environment**](https://github.com/ashwin20051222/OpenClaw-Ollama-Local-Embedded-Testing-Environment) | Offline local GPU-accelerated AI code review and testing environment for embedded C and robotics firmware | C, Ollama, Arch Linux |
| [**ClawBot-Arch**](https://github.com/ashwin20051222/ClawBot-Arch) | Self-hosted OpenClaw AI agent gateway service configuration running via systemd on Arch Linux | Arch Linux, systemd, OpenClaw |

### IoT & Smart Mobility

| Repository | Description | Technologies |
| :--- | :--- | :--- |
| [**Adaptive 4-Way Traffic Signal Controller**](https://github.com/ashwin20051222/Adaptive-4-Way-Traffic-Signal-Control-System-with-Machine-Learning-Based-Siren-and-Visual-Detection) | Direct-GPIO Renesas RA6E2 traffic controller integrated over `SCI9` UART with ESP32-CAM and optional DA16600 TCP bridge | Renesas RA6E2, Embedded C, ESP32-CAM, UART |
| [**EV-GPS**](https://github.com/ashwin20051222/EV-GPS) | ESP32 + GPS + GSM electric bike tracker backed by a PHP API and live Leaflet route-mapping frontend | ESP32, GPS/GSM, PHP, HTML/CSS, Leaflet |
| [**EV & Smart Mobility Dashboards**](https://github.com/ashwin20051222/EV_Bike_Monitoring_system) | Telemetry, battery health, route history, and relay-control web platforms across [`EV_Bike_Monitoring_system`](https://github.com/ashwin20051222/EV_Bike_Monitoring_system), [`YoloRacer-Pet-Monitoring`](https://github.com/ashwin20051222/YoloRacer-Pet-Monitoring) (pet & EV monitoring), and [`YoloRacer-Pet`](https://github.com/ashwin20051222/YoloRacer-Pet) | TypeScript, React / Angular, Tailwind CSS, Supabase |
| [**Railway_project_core**](https://github.com/ashwin20051222/Railway_project_core) | Railway component tracking platform with scan events, RBAC, and local SQLite persistence | React, Vite, Node.js, Express, SQLite |

### Linux & Systems Engineering

| Repository | Description | Technologies |
| :--- | :--- | :--- |
| [**MiniKernal**](https://github.com/ashwin20051222/MiniKernal) | Modular C operating system simulator modeling tick-based CPU scheduling algorithms (FIFO, SJF, Round Robin) and process states | C, Shell |
| [**Docker-for-Linux**](https://github.com/ashwin20051222/Docker-for-Linux) | Multi-distribution Shell installer, setup automation, and uninstaller scripts across Ubuntu, Fedora, and Arch Linux | Bash, Docker |
| [**Ubuntu-Container-Terminal-for-Arch-Linux-via-distrobox**](https://github.com/ashwin20051222/Ubuntu-Container-Terminal-for-Arch-Linux-via-distrobox) | Containerized Ubuntu 24.04 desktop terminal launcher on Arch Linux powered by Distrobox and Podman | Shell, Distrobox, Podman, Arch Linux |
| [**Tanix-TX6-H-Armbian-Linux-Installation-Guide**](https://github.com/ashwin20051222/Tanix-TX6-H-Armbian-Linux-Installation-Guide) | Hands-on hardware teardown, U-Boot troubleshooting, and eMMC mainline Armbian/Debian installation guide for Allwinner H6 TV boxes | Armbian, Debian, U-Boot, Embedded Linux |
| [**Winboot-Download**](https://github.com/ashwin20051222/Winboot-Download) | Linux-to-Windows GRUB one-shot reboot helper utility for dual-boot systems | Shell, GRUB |
| [**Linux-Essential**](https://github.com/ashwin20051222/Linux-Essential) | Dual-boot installation, post-install setup, and troubleshooting reference guides (alongside [`Phone-Link-On-Linux`](https://github.com/ashwin20051222/Phone-Link-On-Linux)) | Linux, Arch Linux, GSConnect |

### Desktop & Full-Stack Applications

| Repository | Description | Technologies |
| :--- | :--- | :--- |
| [**localDoc-convert**](https://github.com/ashwin20051222/localDoc-convert) | Offline Linux document & PDF toolkit featuring 36 local tools with zero cloud uploads | Electron, React, TypeScript, Python, FastAPI |
| [**NotesDesk**](https://github.com/ashwin20051222/NotesDesk) | Local-first study notes app with an AI side panel; **derivative fork of [Thought Desk](https://github.com/kusule1351-hue/thought-desk) by Kusule (`AGPL-3.0-or-later`)** | Tauri, Svelte, Rust, TypeScript, SQLite |
| [**Screener**](https://github.com/ashwin20051222/Screener) | Offline-first Indian equity screening workbench (*ScreenerDesk*) sourced from official exchange filings | Python, TypeScript, React, Makefile |
| [**Docfetch_security_lab**](https://github.com/ashwin20051222/Docfetch_security_lab) | Document retrieval and authorized security-testing lab with web, desktop, and API layers | Python, FastAPI, React, Tauri, Docker |
| [**FlacVault**](https://github.com/ashwin20051222/FlacVault) | Desktop and CLI lossless music library organizer with metadata tagging | Python, Svelte, Go |
| [**Expense-Tracker**](https://github.com/ashwin20051222/Expense-Tracker) | Offline-first personal budgeting, notes-based expense parsing, and local backup web app | TypeScript, React, Vite, Tailwind CSS |
| [**MTF-Calculator**](https://github.com/ashwin20051222/MTF-Calculator) | Margin Trading Facility profit, tax, and holding-cost simulator ([Live Demo](https://ashwin20051222.github.io/MTF-Calculator/)) | TypeScript, React, Vite, Tailwind CSS |
| [**Whatsapp_for_linux**](https://github.com/ashwin20051222/Whatsapp_for_linux) | Unofficial standalone Linux desktop wrapper for WhatsApp Web | Electron, HTML, JavaScript, AppImage |

### Learning & Problem Solving

| Repository | Description | Technologies |
| :--- | :--- | :--- |
| [**LeetCode-Problems**](https://github.com/ashwin20051222/LeetCode-Problems) | Categorized algorithmic problem solutions implemented in C | C |
| [**2026_Placement_Assignment_KCE**](https://github.com/ashwin20051222/2026_Placement_Assignment_KCE) | Embedded C, AVR hardware exercises, data structures, and OS coursework (alongside [`LDD-Placement`](https://github.com/ashwin20051222/LDD-Placement) kernel/socket practice) | C, AVR, Assembly, Makefiles |
| [**makefile_in_c**](https://github.com/ashwin20051222/makefile_in_c) | Incremental C compilation and GNU Make build automation practice | C, Makefile |

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/section-divider-light.svg" />
  <img alt="" src="assets/section-divider-dark.svg" width="100%" />
</picture>
</div>

<a id="technical-skills"></a>

## Technical Skills

| Domain | Verified Technologies |
| :--- | :--- |
| **Programming Languages** | ![C](https://img.shields.io/badge/C-0F172A?style=flat-square&logo=c&logoColor=22D3EE) ![C++](https://img.shields.io/badge/C++-0F172A?style=flat-square&logo=cplusplus&logoColor=22D3EE) ![Rust](https://img.shields.io/badge/Rust-0F172A?style=flat-square&logo=rust&logoColor=22D3EE) ![Python](https://img.shields.io/badge/Python-0F172A?style=flat-square&logo=python&logoColor=22D3EE) ![JavaScript](https://img.shields.io/badge/JavaScript-0F172A?style=flat-square&logo=javascript&logoColor=22D3EE) ![TypeScript](https://img.shields.io/badge/TypeScript-0F172A?style=flat-square&logo=typescript&logoColor=22D3EE) ![Bash](https://img.shields.io/badge/Bash-0F172A?style=flat-square&logo=gnubash&logoColor=22D3EE) ![MATLAB](https://img.shields.io/badge/MATLAB-0F172A?style=flat-square&logo=mathworks&logoColor=22D3EE) |
| **Embedded Systems** | ![ESP32](https://img.shields.io/badge/ESP32-0E7490?style=flat-square&logo=espressif&logoColor=white) ![ESP32-S3](https://img.shields.io/badge/ESP32--S3-0E7490?style=flat-square&logo=espressif&logoColor=white) ![ESP32-CAM](https://img.shields.io/badge/ESP32--CAM-0E7490?style=flat-square&logo=espressif&logoColor=white) ![STM32](https://img.shields.io/badge/STM32-0E7490?style=flat-square&logo=stmicroelectronics&logoColor=white) ![Renesas RA6E2](https://img.shields.io/badge/Renesas_RA6E2-0E7490?style=flat-square) ![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-0E7490?style=flat-square&logo=raspberrypi&logoColor=white) ![AVR](https://img.shields.io/badge/AVR-0E7490?style=flat-square) ![FreeRTOS](https://img.shields.io/badge/FreeRTOS-0E7490?style=flat-square) |
| **AI & Machine Learning** | ![TinyML](https://img.shields.io/badge/TinyML-0F766E?style=flat-square) ![TensorFlow Lite](https://img.shields.io/badge/TensorFlow_Lite-0F766E?style=flat-square&logo=tensorflow&logoColor=white) ![YOLO](https://img.shields.io/badge/YOLO-0F766E?style=flat-square&logo=yolo&logoColor=white) ![Ollama](https://img.shields.io/badge/Ollama-0F766E?style=flat-square&logo=ollama&logoColor=white) ![ONNX](https://img.shields.io/badge/ONNX-0F766E?style=flat-square&logo=onnx&logoColor=white) ![Audio Processing](https://img.shields.io/badge/Audio_Processing-0F766E?style=flat-square) ![Computer Vision](https://img.shields.io/badge/Computer_Vision-0F766E?style=flat-square) ![Local Speech Recognition](https://img.shields.io/badge/Local_Speech_Recognition-0F766E?style=flat-square) |
| **Frontend** | ![React](https://img.shields.io/badge/React-1E293B?style=flat-square&logo=react&logoColor=22D3EE) ![Next.js](https://img.shields.io/badge/Next.js-1E293B?style=flat-square&logo=nextdotjs&logoColor=white) ![Svelte](https://img.shields.io/badge/Svelte-1E293B?style=flat-square&logo=svelte&logoColor=22D3EE) ![HTML5](https://img.shields.io/badge/HTML5-1E293B?style=flat-square&logo=html5&logoColor=22D3EE) ![CSS3](https://img.shields.io/badge/CSS3-1E293B?style=flat-square&logo=css3&logoColor=22D3EE) ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-1E293B?style=flat-square&logo=tailwindcss&logoColor=22D3EE) ![Vite](https://img.shields.io/badge/Vite-1E293B?style=flat-square&logo=vite&logoColor=22D3EE) |
| **Backend & Databases** | ![Node.js](https://img.shields.io/badge/Node.js-0F172A?style=flat-square&logo=nodedotjs&logoColor=14B8A6) ![Express](https://img.shields.io/badge/Express-0F172A?style=flat-square&logo=express&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-0F172A?style=flat-square&logo=fastapi&logoColor=14B8A6) ![PHP](https://img.shields.io/badge/PHP-0F172A?style=flat-square&logo=php&logoColor=14B8A6) ![SQLite](https://img.shields.io/badge/SQLite-0F172A?style=flat-square&logo=sqlite&logoColor=14B8A6) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-0F172A?style=flat-square&logo=postgresql&logoColor=14B8A6) ![Supabase](https://img.shields.io/badge/Supabase-0F172A?style=flat-square&logo=supabase&logoColor=14B8A6) |
| **Desktop Development** | ![Dioxus](https://img.shields.io/badge/Dioxus-0E7490?style=flat-square&logo=rust&logoColor=white) ![Tauri](https://img.shields.io/badge/Tauri-0E7490?style=flat-square&logo=tauri&logoColor=white) ![Electron](https://img.shields.io/badge/Electron-0E7490?style=flat-square&logo=electron&logoColor=white) |
| **Operating Systems & Tools** | ![Linux](https://img.shields.io/badge/Linux-1E293B?style=flat-square&logo=linux&logoColor=22D3EE) ![Arch Linux](https://img.shields.io/badge/Arch_Linux-1E293B?style=flat-square&logo=archlinux&logoColor=22D3EE) ![Ubuntu](https://img.shields.io/badge/Ubuntu-1E293B?style=flat-square&logo=ubuntu&logoColor=22D3EE) ![Git](https://img.shields.io/badge/Git-1E293B?style=flat-square&logo=git&logoColor=22D3EE) ![GitHub](https://img.shields.io/badge/GitHub-1E293B?style=flat-square&logo=github&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-1E293B?style=flat-square&logo=docker&logoColor=22D3EE) ![Podman](https://img.shields.io/badge/Podman-1E293B?style=flat-square&logo=podman&logoColor=22D3EE) ![Distrobox](https://img.shields.io/badge/Distrobox-1E293B?style=flat-square) ![CMake](https://img.shields.io/badge/CMake-1E293B?style=flat-square&logo=cmake&logoColor=22D3EE) |
| **Engineering & Simulation** | ![MATLAB](https://img.shields.io/badge/MATLAB-0F766E?style=flat-square&logo=mathworks&logoColor=white) ![Simulink](https://img.shields.io/badge/Simulink-0F766E?style=flat-square) ![GNU Octave](https://img.shields.io/badge/GNU_Octave-0F766E?style=flat-square&logo=octave&logoColor=white) |

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/section-divider-light.svg" />
  <img alt="" src="assets/section-divider-dark.svg" width="100%" />
</picture>
</div>

<a id="github-activity"></a>

## GitHub Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/github-stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/github-stats-light.svg" />
    <img alt="Live GitHub engineering statistics for ashwin20051222" src="assets/generated/github-stats-dark.svg" width="49%" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/top-languages-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/top-languages-light.svg" />
    <img alt="Primary programming languages across ashwin20051222 repositories" src="assets/generated/top-languages-dark.svg" width="49%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-graph-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/activity-graph-light.svg" />
    <img alt="GitHub contribution streak and 53-week activity graph for ashwin20051222" src="assets/generated/activity-graph-dark.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/contribution-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/contribution-snake-light.svg" />
    <img alt="Animated GitHub contribution grid for ashwin20051222" src="assets/generated/contribution-snake-dark.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <sub>Metrics above are dynamically sourced via the GitHub GraphQL API and automatically refreshed through GitHub Actions.</sub>
</p>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/section-divider-light.svg" />
  <img alt="" src="assets/section-divider-dark.svg" width="100%" />
</picture>
</div>

<a id="connect"></a>

## Connect

<div align="center">

<p>
  <a href="https://github.com/ashwin20051222"><img src="https://img.shields.io/badge/GitHub-ashwin20051222-0F172A?style=flat-square&logo=github&logoColor=22D3EE" alt="GitHub: ashwin20051222" /></a>
  <a href="https://leetcode.com/pKNdn1Mec7"><img src="https://img.shields.io/badge/LeetCode-pKNdn1Mec7-0F172A?style=flat-square&logo=leetcode&logoColor=14B8A6" alt="LeetCode: pKNdn1Mec7" /></a>
</p>

<!-- Pending confirmation before publishing: LinkedIn URL, Public Contact Email, Resume URL -->

> Interested in collaborating on embedded systems, local AI, Linux development, intelligent automation and meaningful engineering projects.

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/footer-banner-light.svg" />
  <img alt="Build practical technology. Optimize resources. Solve meaningful problems." src="assets/footer-banner-dark.svg" width="100%" />
</picture>

</div>
