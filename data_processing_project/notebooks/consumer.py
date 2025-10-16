# consumer.py
from kafka import KafkaConsumer
from river import linear_model, preprocessing
import json

# Connect to Kafka topic
consumer = KafkaConsumer(
    'cdc_events',  # topic name
    bootstrap_servers=['localhost:9092'],
    value_deserializer=lambda x: json.loads(x.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True
)

# Incremental linear regression model
model = preprocessing.StandardScaler() | linear_model.LinearRegression()

print("Consumer started. Listening for CDC events...\n")

for message in consumer:
    event = message.value
    if event["op"] in ["c", "u"]:  # process create/update
        X = {
            "feature1": event["after"]["feature1"],
            "feature2": event["after"]["feature2"]
        }
        y = event["after"]["label"]

        # Incrementally train the model
        model.learn_one(X, y)

        # Predict for the current input
        prediction = model.predict_one(X)

        # Print output
        print(f"CDC event consumed: {event}")
        coef = {k: round(v, 2) for k, v in model["LinearRegression"].weights.items()}
        print(f"Model updated: coefficients = {coef}")
        print(f"Prediction for new input: {round(prediction, 2)}\n")
