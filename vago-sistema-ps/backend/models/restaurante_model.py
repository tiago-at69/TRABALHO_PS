from extensions import db


class Restaurante(db.Model):
    __tablename__ = "restaurantes"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=False)
    endereco = db.Column(db.String(250), nullable=False)
    telefone = db.Column(db.String(30))
    categoria = db.Column(db.String(80))
    criado_em = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "endereco": self.endereco,
            "telefone": self.telefone,
            "categoria": self.categoria
        }

    # ---------- CRUD ----------

    @staticmethod
    def criar(nome, endereco, telefone=None, categoria=None):
        restaurante = Restaurante(nome=nome, endereco=endereco, telefone=telefone, categoria=categoria)
        db.session.add(restaurante)
        db.session.commit()
        return restaurante

    @staticmethod
    def listar_todos():
        return Restaurante.query.order_by(Restaurante.nome).all()

    @staticmethod
    def buscar_por_id(id):
        return Restaurante.query.get_or_404(id)

    def atualizar(self, nome=None, endereco=None, telefone=None, categoria=None):
        if nome is not None:
            self.nome = nome
        if endereco is not None:
            self.endereco = endereco
        if telefone is not None:
            self.telefone = telefone
        if categoria is not None:
            self.categoria = categoria
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
