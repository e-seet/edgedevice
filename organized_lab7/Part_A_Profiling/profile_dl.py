import torch
import torchvision.models as models
import cv2
import time
import numpy as np
import sys

def load_optimized_model(quantize=True):
    if quantize:
        print("Using Quantized MobileNetV2 (Int8)")
        model = models.quantization.mobilenet_v2(weights='DEFAULT', quantize=True)
    else:
        print("Using Standard MobileNetV2 (FP32)")
        model = models.mobilenet_v2(weights='DEFAULT')
    model.eval()
    return model

if __name__ == "__main__":
    # Check for argument: python profile_dl.py --standard
    use_quant = True
    if len(sys.argv) > 1 and sys.argv[1] == "--standard":
        use_quant = False

    model = load_optimized_model(quantize=use_quant)
    latencies = []
    
    print(f"Running {'Quantized' if use_quant else 'Standard'} DL Profiling (100 iterations)...")
    
    # Pre-generate synthetic frame
    frame = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
    input_img = cv2.resize(frame, (224, 224))
    input_tensor = torch.from_numpy(input_img).permute(2, 0, 1).float().unsqueeze(0) / 255.0

    for i in range(100):
        start = time.perf_counter()
        with torch.no_grad():
            output = model(input_tensor)
        end = time.perf_counter()
        latencies.append(end - start)
        
    avg = np.mean(latencies)
    p95 = np.percentile(latencies, 95)
    p99 = np.percentile(latencies, 99)
    
    print(f"\n--- {'Quantized' if use_quant else 'Standard'} DL Results ---")
    print(f"Average Latency: {avg*1000:.2f}ms")
    print(f"p95 Latency:     {p95*1000:.2f}ms")
    print(f"p99 Latency:     {p99*1000:.2f}ms")
    print(f"FPS:             {1/avg:.2f}")
