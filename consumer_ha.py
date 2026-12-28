import pika
from getpass import getpass

credentials = pika.PlainCredentials(
    'ha_test',
    getpass('RabbitMQ password: ')
)

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='rmq02',
        credentials=credentials
    )
)

channel = connection.channel()

channel.queue_declare(
    queue='hello_ha',
    durable=True,
    arguments={'x-queue-type': 'quorum'}
)

def callback(ch, method, properties, body):
    print(" [x] Received:", body.decode('utf-8'))
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue='hello_ha',
    on_message_callback=callback,
    auto_ack=False
)

print(' [*] Connected to rmq02')
print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
