from app.services.rabbitmq_service import enviar_mensagem
from app.services.database_service import listar_tarefas, excluir_todas_tarefas
from app.services.redis_service import buscar_cache, salvar_cache, limpar_cache
from flask import Blueprint, request, jsonify

task_bp = Blueprint("tasks", __name__)

@task_bp.route("/tasks", methods=["POST"])
def create_task():
    
    data = request.get_json()

    if not data or "number" not in data:
        return jsonify({
            "error": "Informe um número"
        }), 400
    if not isinstance(data["number"], int):
        return jsonify({
            "error": "O campo number deve ser um número inteiro"
        }), 400
    number = data["number"]

    mensagem = {
        "number": number,
        "status": "RECEBIDO"
    }

    enviar_mensagem(mensagem)

    return jsonify({
        "message": "Tarefa enviada para a fila!",
        "number": number,
        "status": "RECEBIDO"
    }), 202


@task_bp.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "API funcionando!"
    })


@task_bp.route("/tasks", methods=["GET"])
def get_tasks():

    tarefas_cache = buscar_cache("tarefas")

    if tarefas_cache is not None:

        print("Buscando tarefas no Redis!", flush=True)

        return jsonify({
            "origem": "Redis",
            "cache_hit": True,
            "tarefas": tarefas_cache
        }), 200

    print("Buscando tarefas no PostgreSQL!", flush=True)

    tarefas = listar_tarefas()

    salvar_cache("tarefas", tarefas)

    return jsonify({
        "origem": "PostgreSQL",
        "cache_hit": False,
        "tarefas": tarefas
    }), 200


@task_bp.route("/tasks", methods=["DELETE"])
def delete_tasks():

    excluir_todas_tarefas()

    limpar_cache("tarefas")

    return jsonify({
        "message": "Todas as tarefas foram excluídas!"
    }), 200