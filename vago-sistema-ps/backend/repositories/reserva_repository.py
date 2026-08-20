from sqlalchemy import text
from extensions import db

class ReservaRepository:
    def disponibilidade(self, restaurante_id, data_reserva, pessoas):
        result = db.session.execute(text(
            "SELECT * FROM fn_mesas_disponiveis(:restaurante_id, :data_reserva, :pessoas)"
        ), {"restaurante_id": restaurante_id, "data_reserva": data_reserva, "pessoas": pessoas})
        return [dict(r._mapping) for r in result]

    def criar_com_mesa(self, cliente_id, restaurante_id, mesa_id, data_reserva, pessoas):
        result = db.session.execute(text(
            "SELECT * FROM fn_criar_reserva(:cliente_id,:restaurante_id,:mesa_id,:data_reserva,:pessoas)"
        ), {"cliente_id": cliente_id, "restaurante_id": restaurante_id, "mesa_id": mesa_id,
            "data_reserva": data_reserva, "pessoas": pessoas})
        db.session.commit()
        return dict(result.first()._mapping)

    def confirmar(self, reserva_id):
        result = db.session.execute(text("SELECT * FROM fn_confirmar_reserva(:id)"), {"id": reserva_id})
        db.session.commit()
        return dict(result.first()._mapping)

    def cancelar_nao_confirmadas(self):
        result = db.session.execute(text("SELECT * FROM fn_cancelar_nao_confirmadas()"))
        db.session.commit()
        return [dict(r._mapping) for r in result]
