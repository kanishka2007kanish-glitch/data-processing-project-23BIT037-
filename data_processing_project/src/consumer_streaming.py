# consumer_streaming.py

from kafka import KafkaConsumer
import json

# Initialize Kafka consumer
consumer = KafkaConsumer(
    'sensor_topic',                      # Topic name
    bootstrap_servers='localhost:9092',  # Kafka broker address
    auto_offset_reset='earliest',        # Start from earliest message
    group_id='sensor_group',             # Consumer group
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))  # Deserialize JSON
)

print("Consumer started. Listening for messages...")

# Continuously read messages
for message in consumer:
    data = message.value
    print(f"ID: {data['id']}, Timestamp: {data['timestamp']}, Temp: {data['temp']:.2f}, Humidity: {data['humidity']:.2f}")
