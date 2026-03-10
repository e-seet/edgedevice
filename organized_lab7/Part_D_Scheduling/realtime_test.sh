#!/bin/bash
# Part D: Scheduling and Priorities

echo "--- Running with Standard Priority ---"
python3 ../Part_A_Profiling/profile_audio.py

echo -e "\n--- Running with Real-Time Priority (SCHED_RR 50) ---"
echo "Note: This requires sudo/root permissions on Raspberry Pi."
sudo chrt --rr 50 "$(which python3)" ../Part_A_Profiling/profile_audio.py
