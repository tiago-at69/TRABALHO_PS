from extensions import db


class Reserva(db.Model):
    __tablename__ = "reservas"

    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id", ondelete="CASCADE"), nullable=False)
    restaurante_id = db.Column(db.Integer, db.ForeignKey("restaurantes.id", ondelete="CASCADE"), nullable=False)
    mesa_id = db.Column(db.Integer, db.ForeignKey("mesas.id", ondelete="SET NULL"))
    data_reserva = db.Column(db.DateTime, nullable=False)
    quantidade_pessoas = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="PENDENTE")
    confirmada_em = db.Column(db.DateTime)
    criado_em = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    # ---------- CRUD ----------
    # obs: a criacao de reserva "de verdade" (com regra de mesa disponivel)
    # fica no ReservaRepository, que chama a funcao do banco fn_criar_reserva.
    # aqui ficam so as operacoes basicas.

    @staticmethod
    def listar_todos():
        return Reserva.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Reserva.query.get_or_404(id)

    def atualizar(self, status=None, confirmada_em=None):
        if status is not None:
            self.status = status
        if confirmada_em is not None:
            self.confirmada_em = confirmada_em
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
