from models.cliente_model import Cliente


# Cada caso de uso do sistema tem sua propria classe de Service,
# com um metodo executar() que chama os metodos da Model.

class ListarClientesService:
    def executar(self):
        return Cliente.listar_todos()


class CriarClienteService:
    def executar(self, dados):
        return Cliente.criar(
            nome=dados["nome"],
            email=dados["email"],
            telefone=dados.get("telefone")
        )


class AtualizarClienteService:
    def executar(self, id, dados):
        cliente = Cliente.buscar_por_id(id)
        cliente.atualizar(
            nome=dados.get("nome"),
            email=dados.get("email"),
            telefone=dados.get("telefone")
        )
        return cliente


class RemoverClienteService:
    def executar(self, id):
        cliente = Cliente.buscar_por_id(id)
        cliente.deletar()
