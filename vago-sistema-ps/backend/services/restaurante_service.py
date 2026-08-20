from models.restaurante_model import Restaurante
from repositories.restaurante_repository import RestauranteRepository


# Cada caso de uso do sistema tem sua propria classe de Service,
# com um metodo executar() que chama os metodos da Model (CRUD simples)
# ou os metodos do Repository (consultas mais complexas, com JOIN/filtros).

class ListarRestaurantesService:
    def executar(self):
        return Restaurante.listar_todos()


class CriarRestauranteService:
    def executar(self, dados):
        return Restaurante.criar(
            nome=dados["nome"],
            endereco=dados["endereco"],
            telefone=dados.get("telefone"),
            categoria=dados.get("categoria")
        )


class AtualizarRestauranteService:
    def executar(self, id, dados):
        restaurante = Restaurante.buscar_por_id(id)
        restaurante.atualizar(
            nome=dados.get("nome"),
            endereco=dados.get("endereco"),
            telefone=dados.get("telefone"),
            categoria=dados.get("categoria")
        )
        return restaurante


class RemoverRestauranteService:
    def executar(self, id):
        restaurante = Restaurante.buscar_por_id(id)
        restaurante.deletar()


class RestauranteBuscaService:
    def __init__(self):
        self.repo = RestauranteRepository()

    def executar(self, termo=None, categoria=None, capacidade=None, ordem="avaliacao"):
        return self.repo.buscar(termo, categoria, capacidade, ordem)


class RestauranteRankingService:
    def __init__(self):
        self.repo = RestauranteRepository()

    def executar(self, limite=10):
        return self.repo.ranking(limite)
