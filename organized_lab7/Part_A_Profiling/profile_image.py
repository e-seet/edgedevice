import cv2
import numpy as np
import time

def process_image(image_path, downscale_factor=2):
    img = cv2.imread(image_path)
    if img is None:
        img = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    new_size = (gray.shape[1] // downscale_factor, gray.shape[0] // downscale_factor)
    resized = cv2.resize(gray, new_size, interpolation=cv2.INTER_AREA)

    win_size = (resized.shape[1] // 8 * 8, resized.shape[0] // 8 * 8)
    resized_hog = cv2.resize(resized, win_size)
    
    hog = cv2.HOGDescriptor(_winSize=win_size,
                            _blockSize=(16, 16),
                            _blockStride=(8, 8),
                            _cellSize=(8, 8),
                            _nbins=9)
    features = hog.compute(resized_hog)
    return features

if __name__ == "__main__":
    latencies = []
    print("Running Image Profiling (100 iterations)...")
    
    for i in range(100):
        start = time.perf_counter()
        process_image("test_image.jpg")
        end = time.perf_counter()
        latencies.append(end - start)
        
    avg = np.mean(latencies)
    p95 = np.percentile(latencies, 95)
    p99 = np.percentile(latencies, 99)
    
    print("\n--- Image Profiling Results ---")
    print(f"Average Latency: {avg*1000:.2f}ms")
    print(f"p95 Latency:     {p95*1000:.2f}ms")
    print(f"p99 Latency:     {p99*1000:.2f}ms")
    print(f"FPS:             {1/avg:.2f}")
