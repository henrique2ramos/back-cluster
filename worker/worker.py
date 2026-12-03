
from app.services.database_service import salvar_tarefa
from app.services.redis_service import limpar_cache
import pika
import json
import time
import os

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


def processar_tarefa(canal, metodo, propriedades, corpo):

    mensagem = json.loads(corpo)

    numero = mensagem["number"]

    print(f"Recebi a tarefa: {numero}", flush=True)

    print(f"Processando o número {numero}...", flush=True)

    time.sleep(2)

    salvar_tarefa(numero, "CONCLUIDO")

    limpar_cache("tarefas")

    print(f"Tarefa {numero} concluída e salva no banco!", flush=True)

    canal.basic_ack(
        delivery_tag=metodo.delivery_tag
    )


canal.basic_qos(prefetch_count=1)

canal.basic_consume(
    queue="tasks",
    on_message_callback=processar_tarefa
)

print("Worker aguardando tarefas...", flush=True)

canal.start_consuming()

