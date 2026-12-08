from flask import Blueprint, request, jsonify
from app.services.product_service import cadastrar_produto, listar_produtos
from app.services.redis_service import salvar_cache, buscar_cache, limpar_cache

product_bp = Blueprint("products", __name__)


@product_bp.route("/products", methods=["POST"])
def create_product():

    data = request.get_json()

    if not data or "nome" not in data or "preco" not in data:
        return jsonify({
            "error": "Informe nome e preco"
        }), 400

    if not isinstance(data["nome"], str) or not data["nome"].strip():
        return jsonify({
            "error": "O nome deve ser um texto válido"
        }), 400

    try:
        preco = float(data["preco"])
    except (ValueError, TypeError):
        return jsonify({
            "error": "O preço deve ser numérico"
        }), 400

    if preco < 0:
        return jsonify({
            "error": "O preço não pode ser negativo"
        }), 400

    produto = cadastrar_produto(data["nome"].strip(), preco)

    limpar_cache("produtos")

    return jsonify({
        "message": "Produto cadastrado com sucesso!",
        "produto": produto
    }), 201


@product_bp.route("/products", methods=["GET"])
def get_products():

    produtos = buscar_cache("produtos")

    if produtos:
        return jsonify({
            "origem": "Redis",
            "produtos": produtos
        }), 200

    produtos = listar_produtos()

    salvar_cache("produtos", produtos)

    return jsonify({
        "origem": "PostgreSQL",
        "produtos": produtos
    }), 200
