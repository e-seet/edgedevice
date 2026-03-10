# 🧪 Organized Lab 7: Profiling for Edge Computing

This folder contains organized scripts and shortcuts to help you complete the lab deliverables without getting lost in the commands.

## 📂 Folder Structure
- `Part_A_Profiling/`: Scripts for measuring speed, RAM, and Tail Latency (p99).
- `Part_B_CPU_Cores/`: Testing the difference between 1 core and 4 cores.
- `Part_C_MQTT/`: Measuring End-to-End latency.
- `Part_D_Scheduling/`: Higher priority (chrt) and task isolation.

---

## 📋 Deliverables Tracking

### 10.1 Bottleneck Insight
Find out why the code is slow.
- **Top 3 Functions**:
  ```bash
  python3 -m cProfile -s tottime Part_A_Profiling/profile_image.py
  ```
- **IPC (Instructions Per Cycle)**:
  ```bash
  perf stat python3 Part_A_Profiling/profile_image.py
  ```

### 10.2 Tail Latency (Average vs p99)
Run these scripts; they will automatically calculate the Average and p99 for you!
- **Image**: `python3 Part_A_Profiling/profile_image.py`
- **Audio**: `python3 Part_A_Profiling/profile_audio.py`
- **DL**: `python3 Part_A_Profiling/profile_dl.py`

### 10.3 Optimization Impact (Standard vs Quantized)
Compare the outputs of these two commands:
- **Baseline (Slow)**: `python3 Part_A_Profiling/profile_dl.py --standard`
- **Quantized (Fast)**: `python3 Part_A_Profiling/profile_dl.py`

### 10.4 System Control Verification
- **Real-Time Priority**:
  ```bash
  cd Part_D_Scheduling && bash realtime_test.sh
  ```
- **CPU Isolation**:
  ```bash
  cd Part_B_CPU_Cores && bash core_test.sh
  ```

---

## 🛠️ Quick Setup
Make sure you have installed the requirements first:
```bash
sudo apt update
sudo apt install -y linux-perf time sysstat numactl util-linux python3-psutil mosquitto moreutils
pip install numpy opencv-python sounddevice scipy paho-mqtt matplotlib psutil librosa
```
