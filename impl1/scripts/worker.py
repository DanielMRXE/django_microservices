import json
import pika
from django.core.mail import send_mail
from time import sleep

connection =
pika.BlockingConnection(pika.ConnectionParameters(
    host='localhost',
    credentials=pika.PlainCredentials('myuser','mypassword')))

channel=connection.channel()
channel.queue_declare(queue='mail_queue',
                      durable=True)

def callback(ch, method, properties, body):
    task_message=json.loads(body)
    sleep(10)
    send_mail(
        'your suggestion for improving'
        f'We will incluyde your suggestion' -
        {task_message['suggestion']} -
        into our improvement process. \n\n
        Thanks for your contribution!',
        'quality@xyz.com',
        [task_message['email']],
        fail_silently=False
    )
ch.basic_ack(delivery_tag=method.delivery_tag)

def run():
    channel.basic_qos