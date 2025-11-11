import os, json, time, signal, sys, traceback
import pika

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "guest")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS", "guest")
RABBITMQ_QUEUE = os.getenv("RABBITMQ_QUEUE", "orders")

def connect():
    creds = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
    params = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        credentials=creds,
        heartbeat=30,
        blocked_connection_timeout=300,
        connection_attempts=1,
        retry_delay=2.0,
    )
    return pika.BlockingConnection(params)

def process_order(body: bytes):
    data = json.loads(body.decode())
    print(f"[worker] processed order: {data}", flush=True)
    time.sleep(0.2) 
def consume_loop():
    while True:
        try:
            print(f"[worker] connecting to RabbitMQ at {RABBITMQ_HOST} ...", flush=True)
            conn = connect()
            ch = conn.channel()
            ch.queue_declare(queue=RABBITMQ_QUEUE, durable=True)
            ch.basic_qos(prefetch_count=5)

            def _cb(chx, method, properties, body):
                try:
                    process_order(body)
                    chx.basic_ack(delivery_tag=method.delivery_tag)
                except Exception as e:
                    print(f"[worker] handler error: {e}", flush=True)
                    traceback.print_exc()
                    chx.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

            ch.basic_consume(queue=RABBITMQ_QUEUE, on_message_callback=_cb)
            print("[worker] waiting for messages...", flush=True)
            ch.start_consuming()
        except KeyboardInterrupt:
            print("[worker] interrupted", flush=True)
            return
        except Exception as e:
           
            print(f"[worker] connection error: {e}", flush=True)
            traceback.print_exc()
            time.sleep(3)

def handle_sigterm(*_):
    print("[worker] SIGTERM received, exiting", flush=True)
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGTERM, handle_sigterm)
    consume_loop()
