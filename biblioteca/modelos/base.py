"""Define a classe base declarativa do SQLAlchemy ORM."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe base para todas as entidades mapeadas do sistema."""