from sqlalchemy import text
from extensions import db

class PromocaoRepository:
    def ativas(self, restaurante_id=None):
        result = db.session.execute(text("SELECT * FROM fn_promocoes_ativas(:restaurante_id)"),
                                    {"restaurante_id": restaurante_id})
        return [dict(r._mapping) for r in result]
