#!/usr/bin/env python
# coding=utf-8
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='devops_tasks', durable=True)
channel.basic_publish(exchange='', routing_key='devops_tasks', body='Hello from Dasha!')
connection.close()
