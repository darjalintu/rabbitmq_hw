import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)
channel = connection.channel()

channel.queue_declare(
    queue='hello_ha',
    durable=True,
    arguments={'x-queue-type': 'quorum'}
)

channel.confirm_delivery()

channel.basic_publish(
    exchange='',
    routing_key='hello_ha',
    body='Hello from HA cluster!',
    properties=pika.BasicProperties(delivery_mode=2)
)

print(' [x] Sent Hello from HA cluster!')
connection.close()
