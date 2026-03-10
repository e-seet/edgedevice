import paho.mqtt.client as mqtt
import time
import json

# Configuration
BROKER = "localhost"
TOPIC_SUB = "lab/e2e/processed"
TOPIC_PUB = "lab/e2e/trigger"

def on_message(client, userdata, msg):
    recv_time = time.time_ns()
    payload = json.loads(msg.payload.decode())
    send_time = payload.get("timestamp")
    
    latency_ms = (recv_time - send_time) / 1_000_000
    print(f"Received result! E2E Latency: {latency_ms:.2f}ms")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC_SUB)
client.loop_start()

print("Ready. Sending trigger message...")
# Simulate a sensor trigger with a timestamp
data = {"timestamp": time.time_ns(), "data": "dummy_frame"}
client.publish(TOPIC_SUB, json.dumps(data))

# Keep alive for a bit to receive the response
time.sleep(2)
client.loop_stop()
