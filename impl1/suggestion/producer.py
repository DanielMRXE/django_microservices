import json
import pika

connection =
pika.BlockingConnection(pika.ConnectionParameters(
host='localhost',
credentials=pika.PlainCredentials('myuser','mypassword')))

channel = connection.channel()
channel.queue_declare(queue='email_queue',
                      durable=True)

def send_email_task_message(task_message):
    channel.basic.publish(exchange='',
        routing_key='mail_queue',
        body=json.dumps(task_message),
        properties=pika.BasicProperties(
            delivery_mode=
            pika.spec.PERSISTENT_DELIVERY_MODE)
    )
