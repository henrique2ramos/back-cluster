
import pika
import json
import os

def enviar_mensagem(mensagem):

    credenciais = pika.PlainCredentials(
        os.getenv("RABBITMQ_USER"),
        os.getenv("RABBITMQ_PASSWORD")
    )

    conexao = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=os.getenv("RABBITMQ_HOST"),
            credentials=credenciais
        )
    )

    canal = conexao.channel()

    canal.queue_declare(
        queue="tasks",
        durable=True
    )

    canal.basic_publish(
        exchange="",
        routing_key="tasks",
        body=json.dumps(mensagem),
        properties=pika.BasicProperties(delivery_mode=2)
    )

    conexao.close()

