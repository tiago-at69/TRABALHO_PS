from repositories.promocao_repository import PromocaoRepository
class PromocoesAtivasService:
    def __init__(self): self.repo=PromocaoRepository()
    def executar(self, restaurante_id=None): return self.repo.ativas(restaurante_id)
