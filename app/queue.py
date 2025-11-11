import os, json
import pika

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "guest")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS", "guest")
RABBITMQ_QUEUE = os.getenv("RABBITMQ_QUEUE", "orders")

def _conn():
    creds = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
    params = pika.ConnectionParameters(host=RABBITMQ_HOST, credentials=creds, heartbeat=300)
    return pika.BlockingConnection(params)


def publish_order(payload: dict) -> bool:
    try:
        conn = _conn()
        ch = conn.channel()
        ch.queue_declare(queue=RABBITMQ_QUEUE, durable=True)
        ch.basic_publish(
            exchange="",
            routing_key=RABBITMQ_QUEUE,
            body=json.dumps(payload).encode(),
            properties=pika.BasicProperties(delivery_mode=2),

        )
        conn.close()
        return True
    
    except Exception:
        return False