from flask import Blueprint, jsonify, request

from services.promocao_service import PromocoesAtivasService


# controller de promocoes
class PromocaoController:
    def __init__(self):
        self.blueprint = Blueprint("promocoes", __name__, url_prefix="/api/promocoes")
        self.blueprint.add_url_rule("/ativas", view_func=self.ativas, methods=["GET"])

    def ativas(self):
        resultado = PromocoesAtivasService().executar(request.args.get("restaurante_id", type=int))
        return jsonify(resultado)


promocao_controller = PromocaoController()
promocao_bp = promocao_controller.blueprint
