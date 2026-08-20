from extensions import db


class Cliente(db.Model):
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(160), unique=True, nullable=False)
    telefone = db.Column(db.String(30))
    criado_em = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone
        }

    # ---------- CRUD ----------

    @staticmethod
    def criar(nome, email, telefone=None):
        cliente = Cliente(nome=nome, email=email, telefone=telefone)
        db.session.add(cliente)
        db.session.commit()
        return cliente

    @staticmethod
    def listar_todos():
        return Cliente.query.order_by(Cliente.nome).all()

    @staticmethod
    def buscar_por_id(id):
        return Cliente.query.get_or_404(id)

    def atualizar(self, nome=None, email=None, telefone=None):
        if nome is not None:
            self.nome = nome
        if email is not None:
            self.email = email
        if telefone is not None:
            self.telefone = telefone
        db.session.commit()
        return self

    def deletar(self):
        db.session.delete(self)
        db.session.commit()
