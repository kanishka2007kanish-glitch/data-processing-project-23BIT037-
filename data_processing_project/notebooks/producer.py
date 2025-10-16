# producer.py
from kafka import KafkaProducer
import json
import random
import time

# Connect to Kafka broker
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

print("Producer started. Sending CDC events...\n")

# Simulate 50 CDC events
for i in range(1, 51):
    event = {
        "op": random.choice(["c", "u"]),  # create or update
        "after": {
            "id": i,
            "feature1": round(random.random(), 2),
            "feature2": round(random.random(), 2),
            "label": random.choice([0, 1])
        }
    }
    producer.send('cdc_events', value=event)
    print(f"Produced event: {event}")
    time.sleep(0.1)  # simulate real-time data

producer.flush()
producer.close()
print("\nAll CDC events sent.")
