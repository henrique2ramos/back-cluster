
import redis
import json
import os

conexao = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT")),
    decode_responses=True
)


def salvar_cache(chave, dados):

    conexao.set(
        chave,
        json.dumps(dados),
        ex=60
    )


def buscar_cache(chave):

    dados = conexao.get(chave)

    if dados:
        return json.loads(dados)

    return None


def limpar_cache(chave):

    conexao.delete(chave)

