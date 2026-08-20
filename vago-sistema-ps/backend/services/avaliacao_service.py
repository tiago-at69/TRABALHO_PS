from repositories.avaliacao_repository import AvaliacaoRepository
class ResumoAvaliacoesService:
    def __init__(self): self.repo=AvaliacaoRepository()
    def executar(self, restaurante_id): return self.repo.resumo(restaurante_id)
