from extensions import db


class FilaEspera(db.Model):
    __tablename__ = "filas_espera"

    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id", ondelete="CASCADE"), nullable=False)
    restaurante_id = db.Column(db.Integer, db.ForeignKey("restaurantes.id", ondelete="CASCADE"), nullable=False)
    pessoas = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="AGUARDANDO")
    entrada_em = db.Column(db.DateTime, nullable=False, server_default=db.func.now())
    atendida_em = db.Column(db.DateTime)

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    # ---------- CRUD ----------
    # obs: entrar na fila e chamar o proximo usam regras do banco
    # (fn_entrar_fila, fn_chamar_proximo), entao ficam no FilaRepository.
    # aqui ficam so as operacoes basicas de CRUD.

    @staticmethod
    def listar_todos():
        return FilaEspera.query.all()

    @staticmethod
    def buscar_por_id(id):
        return FilaEspera.query.get_or_404(id)

    def atualizar(self, status=None, atendida_em=None):
        if status is not None:
            self.status = status
        if atendida_em is not None:
            self.atendida_em = atendida_em
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
