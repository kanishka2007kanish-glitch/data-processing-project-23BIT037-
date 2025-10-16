import json, time, random
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

topic = "sensor_topic"

for i in range(1000):
    msg = {
        "id": i,
        "timestamp": time.time(),
        "temp": 20 + random.random() * 5,
        "humidity": random.random() * 100
    }
    producer.send(topic, msg)
    time.sleep(0.1)  # 0.1 second delay between messages

producer.flush()
print("Finished sending messages!")
