#!/bin/bash
# Part B: Single Core vs Multi-Core Comparison

echo "--- Running on Single Core (Core 0) ---"
taskset -c 0 python3 ../Part_A_Profiling/profile_image.py

echo -e "\n--- Running on All Cores (0-3) ---"
taskset -c 0-3 python3 ../Part_A_Profiling/profile_image.py
