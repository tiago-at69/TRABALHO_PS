from extensions import db


class Promocao(db.Model):
    __tablename__ = "promocoes"

    id = db.Column(db.Integer, primary_key=True)
    restaurante_id = db.Column(db.Integer, db.ForeignKey("restaurantes.id", ondelete="CASCADE"), nullable=False)
    titulo = db.Column(db.String(150), nullable=False)
    descricao = db.Column(db.Text)
    percentual_desconto = db.Column(db.Numeric(5, 2), nullable=False)
    inicio = db.Column(db.DateTime, nullable=False)
    fim = db.Column(db.DateTime, nullable=False)
    ativa = db.Column(db.Boolean, nullable=False, default=True)

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    # ---------- CRUD ----------

    @staticmethod
    def criar(restaurante_id, titulo, percentual_desconto, inicio, fim, descricao=None, ativa=True):
        promocao = Promocao(
            restaurante_id=restaurante_id,
            titulo=titulo,
            percentual_desconto=percentual_desconto,
            inicio=inicio,
            fim=fim,
            descricao=descricao,
            ativa=ativa
        )
        db.session.add(promocao)
        db.session.commit()
        return promocao

    @staticmethod
    def listar_todos():
        return Promocao.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Promocao.query.get_or_404(id)

    def atualizar(self, titulo=None, descricao=None, percentual_desconto=None, ativa=None):
        if titulo is not None:
            self.titulo = titulo
        if descricao is not None:
            self.descricao = descricao
        if percentual_desconto is not None:
            self.percentual_desconto = percentual_desconto
        if ativa is not None:
            self.ativa = ativa
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
