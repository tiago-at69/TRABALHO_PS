from repositories.cardapio_repository import CardapioRepository
class BuscarCardapioService:
    def __init__(self): self.repo=CardapioRepository()
    def executar(self, restaurante_id, termo=None): return self.repo.buscar(restaurante_id, termo)
