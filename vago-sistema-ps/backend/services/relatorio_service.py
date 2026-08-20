from repositories.relatorio_repository import RelatorioRepository
class RelatorioOcupacaoService:
    def __init__(self): self.repo=RelatorioRepository()
    def executar(self, restaurante_id, inicio, fim): return self.repo.ocupacao(restaurante_id, inicio, fim)
class RelatorioResumoService:
    def __init__(self): self.repo=RelatorioRepository()
    def executar(self, restaurante_id, inicio, fim): return self.repo.resumo(restaurante_id, inicio, fim)
