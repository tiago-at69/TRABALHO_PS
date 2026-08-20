from sqlalchemy import text
from extensions import db

class RestauranteRepository:
    def buscar(self, termo=None, categoria=None, capacidade=None, ordem="avaliacao"):
        sql = "SELECT * FROM fn_buscar_restaurantes(:termo, :categoria, :capacidade, :ordem)"
        result = db.session.execute(text(sql), {
            "termo": termo or None, "categoria": categoria or None,
            "capacidade": capacidade, "ordem": ordem
        })
        return [dict(r._mapping) for r in result]

    def ranking(self, limite=10):
        result = db.session.execute(text("SELECT * FROM fn_ranking_restaurantes(:limite)"), {"limite": limite})
        return [dict(r._mapping) for r in result]
