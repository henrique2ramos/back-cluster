
import psycopg2
import os


def conectar_banco():

    conexao = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        port=os.getenv("POSTGRES_PORT")
    )

    return conexao


def salvar_tarefa(numero, status):

    conexao = conectar_banco()
    cursor = None

    try:

        cursor = conexao.cursor()

        comando = """
            INSERT INTO tarefas (numero, status)
            VALUES (%s, %s)
        """

        cursor.execute(comando, (numero, status))

        conexao.commit()

    finally:

        if cursor:
            cursor.close()

        conexao.close()


def listar_tarefas():

    conexao = conectar_banco()
    cursor = None

    try:

        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM tarefas ORDER BY id")

        resultados = cursor.fetchall()

        tarefas = []

        for tarefa in resultados:

            dados = {
                "id": tarefa[0],
                "numero": tarefa[1],
                "status": tarefa[2],
                "criado_em": str(tarefa[3])
            }

            tarefas.append(dados)

        return tarefas

    finally:

        if cursor:
            cursor.close()

        conexao.close()


def excluir_todas_tarefas():

    conexao = conectar_banco()
    cursor = None

    try:

        cursor = conexao.cursor()

        cursor.execute("DELETE FROM tarefas")

        conexao.commit()

    finally:

        if cursor:
            cursor.close()

        conexao.close()

