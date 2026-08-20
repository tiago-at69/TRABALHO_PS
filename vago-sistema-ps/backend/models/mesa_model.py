from extensions import db


class Mesa(db.Model):
    __tablename__ = "mesas"

    id = db.Column(db.Integer, primary_key=True)
    restaurante_id = db.Column(db.Integer, db.ForeignKey("restaurantes.id", ondelete="CASCADE"), nullable=False)
    numero = db.Column(db.Integer, nullable=False)
    capacidade = db.Column(db.Integer, nullable=False)
    ativa = db.Column(db.Boolean, nullable=False, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "restaurante_id": self.restaurante_id,
            "numero": self.numero,
            "capacidade": self.capacidade,
            "ativa": self.ativa
        }

    # ---------- CRUD ----------

    @staticmethod
    def criar(restaurante_id, numero, capacidade, ativa=True):
        mesa = Mesa(restaurante_id=restaurante_id, numero=numero, capacidade=capacidade, ativa=ativa)
        db.session.add(mesa)
        db.session.commit()
        return mesa

    @staticmethod
    def listar_todos():
        return Mesa.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Mesa.query.get_or_404(id)

    def atualizar(self, numero=None, capacidade=None, ativa=None):
        if numero is not None:
            self.numero = numero
        if capacidade is not None:
            self.capacidade = capacidade
        if ativa is not None:
            self.ativa = ativa
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
