from flask import Blueprint, jsonify, request

from services.fila_service import EntrarFilaService, PosicaoFilaService, ChamarProximoFilaService


# controller da fila de espera
class FilaController:
    def __init__(self):
        self.blueprint = Blueprint("fila", __name__, url_prefix="/api/fila")
        self.blueprint.add_url_rule("", view_func=self.entrar, methods=["POST"])
        self.blueprint.add_url_rule("/<int:restaurante_id>/posicao", view_func=self.posicao, methods=["GET"])
        self.blueprint.add_url_rule(
            "/<int:restaurante_id>/chamar-proximo", view_func=self.chamar, methods=["POST"]
        )

    def entrar(self):
        d = request.get_json() or {}
        resultado = EntrarFilaService().executar(
            int(d["cliente_id"]), int(d["restaurante_id"]), int(d["pessoas"])
        )
        return jsonify(resultado), 201

    def posicao(self, restaurante_id):
        resultado = PosicaoFilaService().executar(restaurante_id, request.args.get("fila_id", type=int))
        return jsonify(resultado)

    def chamar(self, restaurante_id):
        row = ChamarProximoFilaService().executar(restaurante_id)
        return jsonify(row or {"mensagem": "Fila vazia"}), 200


fila_controller = FilaController()
fila_bp = fila_controller.blueprint
