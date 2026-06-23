from consumer import create_consumer

consumer = create_consumer()

for message in consumer:

    print("DLQ MESSAGE:", message.value, flush=True)
