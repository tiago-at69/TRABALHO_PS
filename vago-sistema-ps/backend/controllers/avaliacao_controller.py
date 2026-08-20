from flask import Blueprint, jsonify

from services.avaliacao_service import ResumoAvaliacoesService


# controller de avaliacoes, so tem a rota de resumo
class AvaliacaoController:
    def __init__(self):
        self.blueprint = Blueprint("avaliacoes", __name__, url_prefix="/api/avaliacoes")
        self.blueprint.add_url_rule(
            "/restaurante/<int:restaurante_id>/resumo", view_func=self.resumo, methods=["GET"]
        )

    def resumo(self, restaurante_id):
        resultado = ResumoAvaliacoesService().executar(restaurante_id)
        return jsonify(resultado)


avaliacao_controller = AvaliacaoController()
avaliacao_bp = avaliacao_controller.blueprint
