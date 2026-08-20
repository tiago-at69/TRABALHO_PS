from flask import Blueprint, jsonify, request

from services.cliente_service import (
    ListarClientesService,
    CriarClienteService,
    AtualizarClienteService,
    RemoverClienteService,
)


# controller de clientes (CRUD basico)
class ClienteController:
    def __init__(self):
        self.blueprint = Blueprint("clientes", __name__, url_prefix="/api/clientes")
        self.blueprint.add_url_rule("", view_func=self.listar, methods=["GET"])
        self.blueprint.add_url_rule("", view_func=self.criar, methods=["POST"])
        self.blueprint.add_url_rule("/<int:id>", view_func=self.atualizar, methods=["PUT"])
        self.blueprint.add_url_rule("/<int:id>", view_func=self.remover, methods=["DELETE"])

    def listar(self):
        clientes = ListarClientesService().executar()
        return jsonify([c.to_dict() for c in clientes])

    def criar(self):
        dados = request.get_json() or {}
        cliente = CriarClienteService().executar(dados)
        return jsonify(cliente.to_dict()), 201

    def atualizar(self, id):
        dados = request.get_json() or {}
        cliente = AtualizarClienteService().executar(id, dados)
        return jsonify(cliente.to_dict())

    def remover(self, id):
        RemoverClienteService().executar(id)
        return jsonify({"mensagem": "Cliente removido"})


cliente_controller = ClienteController()
cliente_bp = cliente_controller.blueprint
