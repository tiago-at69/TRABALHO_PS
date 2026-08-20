from sqlalchemy import text
from extensions import db

class RelatorioRepository:
    def ocupacao(self, restaurante_id, inicio, fim):
        result = db.session.execute(text("SELECT * FROM fn_relatorio_ocupacao(:restaurante_id,:inicio,:fim)"),
                                    {"restaurante_id": restaurante_id, "inicio": inicio, "fim": fim})
        return [dict(r._mapping) for r in result]

    def resumo(self, restaurante_id, inicio, fim):
        result = db.session.execute(text("SELECT * FROM fn_relatorio_resumo(:restaurante_id,:inicio,:fim)"),
                                    {"restaurante_id": restaurante_id, "inicio": inicio, "fim": fim})
        row=result.first()
        return dict(row._mapping) if row else {}
