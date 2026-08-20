from repositories.fila_repository import FilaRepository

class EntrarFilaService:
    def __init__(self): self.repo=FilaRepository()
    def executar(self, cliente_id, restaurante_id, pessoas):
        return self.repo.entrar(cliente_id, restaurante_id, pessoas)

class PosicaoFilaService:
    def __init__(self): self.repo=FilaRepository()
    def executar(self, restaurante_id, fila_id=None): return self.repo.posicao(restaurante_id, fila_id)

class ChamarProximoFilaService:
    def __init__(self): self.repo=FilaRepository()
    def executar(self, restaurante_id): return self.repo.chamar_proximo(restaurante_id)
