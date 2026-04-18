from kafka import KafkaConsumer
import json
import requests

consumer = KafkaConsumer(
    'transactions',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

for msg in consumer:
    requests.post("http://localhost:8000/predict_fraud", json=msg.value)