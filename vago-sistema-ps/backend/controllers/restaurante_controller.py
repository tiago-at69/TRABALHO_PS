from flask import Blueprint, jsonify, request

from services.restaurante_service import (
    ListarRestaurantesService,
    CriarRestauranteService,
    AtualizarRestauranteService,
    RemoverRestauranteService,
    RestauranteBuscaService,
    RestauranteRankingService,
)


# controller de restaurantes (CRUD + busca/ranking)
class RestauranteController:
    def __init__(self):
        self.blueprint = Blueprint("restaurantes", __name__, url_prefix="/api/restaurantes")
        self.blueprint.add_url_rule("", view_func=self.listar, methods=["GET"])
        self.blueprint.add_url_rule("", view_func=self.criar, methods=["POST"])
        self.blueprint.add_url_rule("/<int:id>", view_func=self.atualizar, methods=["PUT"])
        self.blueprint.add_url_rule("/<int:id>", view_func=self.remover, methods=["DELETE"])
        self.blueprint.add_url_rule("/buscar", view_func=self.buscar, methods=["GET"])
        self.blueprint.add_url_rule("/ranking", view_func=self.ranking, methods=["GET"])

    def listar(self):
        restaurantes = ListarRestaurantesService().executar()
        return jsonify([r.to_dict() for r in restaurantes])

    def criar(self):
        dados = request.get_json() or {}
        restaurante = CriarRestauranteService().executar(dados)
        return jsonify(restaurante.to_dict()), 201

    def atualizar(self, id):
        dados = request.get_json() or {}
        restaurante = AtualizarRestauranteService().executar(id, dados)
        return jsonify(restaurante.to_dict())

    def remover(self, id):
        RemoverRestauranteService().executar(id)
        return jsonify({"mensagem": "Restaurante removido"})

    def buscar(self):
        resultado = RestauranteBuscaService().executar(
            request.args.get("termo"),
            request.args.get("categoria"),
            request.args.get("capacidade", type=int),
            request.args.get("ordem", "avaliacao"),
        )
        return jsonify(resultado)

    def ranking(self):
        resultado = RestauranteRankingService().executar(request.args.get("limite", 10, type=int))
        return jsonify(resultado)


restaurante_controller = RestauranteController()
restaurante_bp = restaurante_controller.blueprint
