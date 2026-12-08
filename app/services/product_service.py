from app.services.database_service import conectar_banco


def cadastrar_produto(nome, preco):

    conexao = conectar_banco()

    cursor = conexao.cursor()

    comando = """
        INSERT INTO produtos (nome, preco)
        VALUES (%s, %s)
        RETURNING id, nome, preco, criado_em
    """

    cursor.execute(comando, (nome, preco))

    resultado = cursor.fetchone()

    conexao.commit()

    produto = {
        "id": resultado[0],
        "nome": resultado[1],
        "preco": float(resultado[2]),
        "criado_em": str(resultado[3])
    }

    cursor.close()
    conexao.close()

    return produto


def listar_produtos():

    conexao = conectar_banco()

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM produtos ORDER BY id")

    resultados = cursor.fetchall()

    produtos = []

    for produto in resultados:

        dados = {
            "id": produto[0],
            "nome": produto[1],
            "preco": float(produto[2]),
            "criado_em": str(produto[3])
        }

        produtos.append(dados)

    cursor.close()
    conexao.close()

    return produtos
