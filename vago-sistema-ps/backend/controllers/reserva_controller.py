from flask import Blueprint, jsonify, request

from services.reserva_service import (
    DisponibilidadeService,
    CriarReservaService,
    ConfirmarReservaService,
    CancelarNaoConfirmadasService,
)


# controller de reservas
class ReservaController:
    def __init__(self):
        self.blueprint = Blueprint("reservas", __name__, url_prefix="/api/reservas")
        self.blueprint.add_url_rule("/disponibilidade", view_func=self.disponibilidade, methods=["GET"])
        self.blueprint.add_url_rule("", view_func=self.criar, methods=["POST"])
        self.blueprint.add_url_rule("/<int:id>/confirmar", view_func=self.confirmar, methods=["PATCH"])
        self.blueprint.add_url_rule(
            "/cancelar-nao-confirmadas", view_func=self.cancelar_automaticamente, methods=["POST"]
        )

    def disponibilidade(self):
        d = request.args
        resultado = DisponibilidadeService().executar(
            int(d["restaurante_id"]), d["data_reserva"], int(d["pessoas"])
        )
        return jsonify(resultado)

    def criar(self):
        try:
            resultado = CriarReservaService().executar(request.get_json() or {})
            return jsonify(resultado), 201
        except ValueError as e:
            return jsonify({"erro": str(e)}), 409

    def confirmar(self, id):
        try:
            resultado = ConfirmarReservaService().executar(id)
            return jsonify(resultado)
        except Exception as e:
            return jsonify({"erro": str(e)}), 400

    def cancelar_automaticamente(self):
        resultado = CancelarNaoConfirmadasService().executar()
        return jsonify(resultado)


reserva_controller = ReservaController()
reserva_bp = reserva_controller.blueprint
