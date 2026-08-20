from sqlalchemy import text
from extensions import db

class FilaRepository:
    def posicao(self, restaurante_id, fila_id=None):
        result = db.session.execute(text("SELECT * FROM fn_posicao_fila(:restaurante_id,:fila_id)"),
                                    {"restaurante_id": restaurante_id, "fila_id": fila_id})
        return [dict(r._mapping) for r in result]

    def entrar(self, cliente_id, restaurante_id, pessoas):
        result = db.session.execute(text("SELECT * FROM fn_entrar_fila(:cliente_id,:restaurante_id,:pessoas)"),
                                    {"cliente_id": cliente_id, "restaurante_id": restaurante_id, "pessoas": pessoas})
        db.session.commit()
        return dict(result.first()._mapping)

    def chamar_proximo(self, restaurante_id):
        result = db.session.execute(text("SELECT * FROM fn_chamar_proximo(:restaurante_id)"),
                                    {"restaurante_id": restaurante_id})
        db.session.commit()
        row=result.first()
        return dict(row._mapping) if row else None
