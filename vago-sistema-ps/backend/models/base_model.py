from extensions import db


class CRUDMixin:
    """
    Mixin que concentra as operações CRUD básicas (Create, Read, Update, Delete)
    para as classes Model, conforme a arquitetura da disciplina.

    Consultas mais elaboradas (JOINs, filtros complexos, chamadas a funções do
    banco, etc.) NÃO pertencem a este mixin — essas ficam nas classes Repository.
    """

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    # ------------------------------------------------------------------ #
    # Create
    # ------------------------------------------------------------------ #
    @classmethod
    def criar(cls, **dados):
        instancia = cls(**dados)
        db.session.add(instancia)
        db.session.commit()
        return instancia

    # ------------------------------------------------------------------ #
    # Read
    # ------------------------------------------------------------------ #
    @classmethod
    def listar_todos(cls, order_by=None):
        query = cls.query
        if order_by is not None:
            query = query.order_by(order_by)
        return query.all()

    @classmethod
    def buscar_por_id(cls, id):
        return cls.query.get(id)

    @classmethod
    def buscar_por_id_ou_404(cls, id):
        return cls.query.get_or_404(id)

    # ------------------------------------------------------------------ #
    # Update
    # ------------------------------------------------------------------ #
    def atualizar(self, **dados):
        for chave, valor in dados.items():
            if hasattr(self, chave):
                setattr(self, chave, valor)
        db.session.commit()
        return self

    # ------------------------------------------------------------------ #
    # Delete
    # ------------------------------------------------------------------ #
    def remover(self):
        db.session.delete(self)
        db.session.commit()
