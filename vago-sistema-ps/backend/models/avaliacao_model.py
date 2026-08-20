from extensions import db


class Avaliacao(db.Model):
    __tablename__ = "avaliacoes"

    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id", ondelete="CASCADE"), nullable=False)
    restaurante_id = db.Column(db.Integer, db.ForeignKey("restaurantes.id", ondelete="CASCADE"), nullable=False)
    nota = db.Column(db.Integer, nullable=False)
    comentario = db.Column(db.Text)
    criado_em = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    # ---------- CRUD ----------

    @staticmethod
    def criar(cliente_id, restaurante_id, nota, comentario=None):
        avaliacao = Avaliacao(
            cliente_id=cliente_id,
            restaurante_id=restaurante_id,
            nota=nota,
            comentario=comentario
        )
        db.session.add(avaliacao)
        db.session.commit()
        return avaliacao

    @staticmethod
    def listar_todos():
        return Avaliacao.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Avaliacao.query.get_or_404(id)

    def atualizar(self, nota=None, comentario=None):
        if nota is not None:
            self.nota = nota
        if comentario is not None:
            self.comentario = comentario
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
