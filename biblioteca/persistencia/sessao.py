"""Gerenciamento centralizado de sessões do SQLAlchemy ORM."""

from sqlalchemy.orm import Session, sessionmaker

from persistencia.banco import engine

SessionLocal = sessionmaker(
    bind=engine,
    class_=Session,
    expire_on_commit=False,
)


def criar_sessao() -> Session:
    """Cria e retorna uma nova instância de Session conectada ao banco SQLite."""
    return SessionLocal()