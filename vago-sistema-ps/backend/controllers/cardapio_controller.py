from flask import Blueprint, jsonify, request

from services.cardapio_service import BuscarCardapioService


# controller do cardapio, so tem a rota de busca
class CardapioController:
    def __init__(self):
        self.blueprint = Blueprint("cardapio", __name__, url_prefix="/api/cardapios")
        self.blueprint.add_url_rule("/<int:restaurante_id>", view_func=self.buscar, methods=["GET"])

    def buscar(self, restaurante_id):
        resultado = BuscarCardapioService().executar(restaurante_id, request.args.get("termo"))
        return jsonify(resultado)


cardapio_controller = CardapioController()
cardapio_bp = cardapio_controller.blueprint
