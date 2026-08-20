from repositories.reserva_repository import ReservaRepository

class DisponibilidadeService:
    def __init__(self): self.repo=ReservaRepository()
    def executar(self, restaurante_id, data_reserva, pessoas):
        return self.repo.disponibilidade(restaurante_id, data_reserva, pessoas)

class CriarReservaService:
    def __init__(self): self.repo=ReservaRepository()
    def executar(self, dados):
        disponiveis=self.repo.disponibilidade(dados["restaurante_id"], dados["data_reserva"], dados["pessoas"])
        if not any(int(m["id"]) == int(dados["mesa_id"]) for m in disponiveis):
            raise ValueError("Mesa indisponível para a data/quantidade informada.")
        return self.repo.criar_com_mesa(**dados)

class ConfirmarReservaService:
    def __init__(self): self.repo=ReservaRepository()
    def executar(self, reserva_id): return self.repo.confirmar(reserva_id)

class CancelarNaoConfirmadasService:
    def __init__(self): self.repo=ReservaRepository()
    def executar(self): return self.repo.cancelar_nao_confirmadas()
