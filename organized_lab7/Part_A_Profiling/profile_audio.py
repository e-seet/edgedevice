import librosa
import numpy as np
import time

def extract_features(audio_path, sample_rate=16000):
    try:
        y, sr = librosa.load(audio_path, sr=sample_rate)
    except:
        # Generate 1 second of white noise if file is missing
        y = np.random.uniform(-1, 1, sample_rate)
        sr = sample_rate

    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfcc_mean = np.mean(mfccs, axis=1)
    return mfcc_mean

if __name__ == "__main__":
    latencies = []
    print("Running Audio Profiling (100 iterations)...")
    
    for i in range(100):
        start = time.perf_counter()
        extract_features("test.wav")
        end = time.perf_counter()
        latencies.append(end - start)
        
    avg = np.mean(latencies)
    p95 = np.percentile(latencies, 95)
    p99 = np.percentile(latencies, 99)
    
    print("\n--- Audio Profiling Results ---")
    print(f"Average Latency: {avg*1000:.2f}ms")
    print(f"p95 Latency:     {p95*1000:.2f}ms")
    print(f"p99 Latency:     {p99*1000:.2f}ms")
    print(f"FPS equivalent:  {1/avg:.2f}")
