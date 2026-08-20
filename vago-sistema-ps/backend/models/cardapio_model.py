from extensions import db


class Cardapio(db.Model):
    __tablename__ = "cardapios"

    id = db.Column(db.Integer, primary_key=True)
    restaurante_id = db.Column(db.Integer, db.ForeignKey("restaurantes.id", ondelete="CASCADE"), nullable=False)
    nome = db.Column(db.String(150), nullable=False)
    descricao = db.Column(db.Text)
    preco = db.Column(db.Numeric(10, 2), nullable=False)
    disponivel = db.Column(db.Boolean, nullable=False, default=True)

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    # ---------- CRUD ----------

    @staticmethod
    def criar(restaurante_id, nome, preco, descricao=None, disponivel=True):
        item = Cardapio(
            restaurante_id=restaurante_id,
            nome=nome,
            preco=preco,
            descricao=descricao,
            disponivel=disponivel
        )
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def listar_todos():
        return Cardapio.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Cardapio.query.get_or_404(id)

    def atualizar(self, nome=None, descricao=None, preco=None, disponivel=None):
        if nome is not None:
            self.nome = nome
        if descricao is not None:
            self.descricao = descricao
        if preco is not None:
            self.preco = preco
        if disponivel is not None:
            self.disponivel = disponivel
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
