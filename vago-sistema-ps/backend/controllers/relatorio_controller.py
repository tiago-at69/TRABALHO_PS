from flask import Blueprint, jsonify, request

from services.relatorio_service import RelatorioOcupacaoService, RelatorioResumoService


# controller dos relatorios gerenciais
class RelatorioController:
    def __init__(self):
        self.blueprint = Blueprint("relatorios", __name__, url_prefix="/api/relatorios")
        self.blueprint.add_url_rule("/ocupacao", view_func=self.ocupacao, methods=["GET"])
        self.blueprint.add_url_rule("/resumo", view_func=self.resumo, methods=["GET"])

    def _periodo(self):
        d = request.args
        if not d.get("restaurante_id") or not d.get("inicio") or not d.get("fim"):
            raise ValueError("Informe restaurante_id, inicio e fim.")
        return int(d["restaurante_id"]), d["inicio"], d["fim"]

    def ocupacao(self):
        try:
            resultado = RelatorioOcupacaoService().executar(*self._periodo())
            return jsonify(resultado)
        except ValueError as e:
            return jsonify({"erro": str(e)}), 400

    def resumo(self):
        try:
            resultado = RelatorioResumoService().executar(*self._periodo())
            return jsonify(resultado)
        except ValueError as e:
            return jsonify({"erro": str(e)}), 400


relatorio_controller = RelatorioController()
relatorio_bp = relatorio_controller.blueprint
