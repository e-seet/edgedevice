# 📖 INF2009 Lab 7: Execution Guide

This folder simplifies the "Profiling for Edge Computing" lab. Follow these steps sequentially to gather all the data required for your report.

---

## ⚡ Quick Start: Setup Environment
Before running anything, ensure your Raspberry Pi has the required libraries. Run these in your terminal:

```bash
# 1. Install System Tools
sudo apt update
sudo apt install -y linux-perf time sysstat numactl util-linux python3-psutil mosquitto moreutils

# 2. Install Python Libraries
pip install numpy opencv-python sounddevice scipy paho-mqtt matplotlib psutil librosa torch torchvision
```

---

## 📊 Phase 1: Profiling (Deliverables 10.1 & 10.2)
Use these scripts to get **Average vs p99 Latency** and find **Bottlenecks**.

### 1. Image Processing
*   **Get Latency Stats**: `python3 Part_A_Profiling/profile_image.py`
*   **Find Bottlenecks**: `python3 -m cProfile -s tottime Part_A_Profiling/profile_image.py`

### 2. Audio Analytics
*   **Get Latency Stats**: `python3 Part_A_Profiling/profile_audio.py`
*   **Hardware Counters**: `perf stat python3 Part_A_Profiling/profile_audio.py`

### 3. Deep Learning (Optimization Impact)
*   **Run Standard (Slow)**: `python3 Part_A_Profiling/profile_dl.py --standard`
*   **Run Quantized (Fast)**: `python3 Part_A_Profiling/profile_dl.py`
*   *Note: Compare the FPS and RAM (RSS) between these two.*

---

## ⚙️ Phase 2: OS Controls (Deliverables 10.4)
These tests show you how to control the Raspberry Pi's CPU.

### 1. CPU Core Testing (Single vs Multi-core)
Run this script to see how pinning a task to Core 0 affects performance:
```bash
cd Part_B_CPU_Cores
bash core_test.sh
```

### 2. Real-Time Priority (chrt)
Run this to see how giving a script "VIP status" (SCHED_RR) affects its timing:
```bash
cd Part_D_Scheduling
bash realtime_test.sh
```

---

## 🌐 Phase 3: MQTT Latency (Deliverable 10.4b)
Measure how long it takes for a message to go through the network:
```bash
python3 Part_C_MQTT/mqtt_latency.py
```

---

## 🧠 How to read your results for the Report:
| Metric | Where to find it? | Why it matters? |
| :--- | :--- | :--- |
| **Average Latency** | Printed by all `profile_*.py` scripts | General speed of the system. |
| **p99 Latency** | Printed by all `profile_*.py` scripts | The "worst case" speed; critical for real-time. |
| **RSS (Memory)** | Look at "Maximum resident set size" from `time -v` | Physical RAM usage. |
| **IPC** | Look at "insn per cycle" in `perf stat` | Tells you if the CPU is efficient (>1.0) or stalled (<1.0). |

---

> [!TIP]
> If a script fails because a file is missing (like `test.wav`), don't worry! I've programmed these scripts to generate "Synthetic Data" automatically so you can keep profiling without needing a camera or microphone.
