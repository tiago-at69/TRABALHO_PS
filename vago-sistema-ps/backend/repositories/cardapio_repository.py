from sqlalchemy import text
from extensions import db

class CardapioRepository:
    def buscar(self, restaurante_id, termo=None, disponivel=True):
        result = db.session.execute(text("SELECT * FROM fn_buscar_cardapio(:restaurante_id,:termo,:disponivel)"),
                                    {"restaurante_id": restaurante_id, "termo": termo or None, "disponivel": disponivel})
        return [dict(r._mapping) for r in result]
