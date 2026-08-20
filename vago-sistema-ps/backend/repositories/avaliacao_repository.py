from sqlalchemy import text
from extensions import db

class AvaliacaoRepository:
    def resumo(self, restaurante_id):
        result = db.session.execute(text("SELECT * FROM fn_resumo_avaliacoes(:restaurante_id)"),
                                    {"restaurante_id": restaurante_id})
        row=result.first()
        return dict(row._mapping) if row else {}
