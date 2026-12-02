"""Configuração da engine SQLite e criação das tabelas via SQLAlchemy ORM."""

from pathlib import Path
from typing import Any

from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError

from excecoes.excecoes import BancoDadosError
from modelos.base import Base

DIRETORIO_DADOS: Path = Path(__file__).resolve().parent.parent / "dados"
DIRETORIO_DADOS.mkdir(parents=True, exist_ok=True)

CAMINHO_BANCO: Path = DIRETORIO_DADOS / "biblioteca.db"
URL_BANCO: str = f"sqlite:///{CAMINHO_BANCO}"

engine: Engine = create_engine(URL_BANCO, echo=False)


@event.listens_for(engine, "connect")
def _ativar_chaves_estrangeiras_sqlite(dbapi_connection: Any, _connection_record: Any) -> None:
    """Garante a verificação de integridade referencial (FOREIGN KEY) no SQLite."""
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def inicializar_banco() -> None:
    """Importa os modelos e cria todas as tabelas no banco de dados caso não existam."""
    try:
        # Importa os modelos para registrá-los nos metadados da classe Base
        import modelos.emprestimo  # noqa: F401
        import modelos.livro  # noqa: F401
        import modelos.usuario  # noqa: F401

        Base.metadata.create_all(bind=engine)
    except SQLAlchemyError as erro:
        raise BancoDadosError(
            f"Erro ao inicializar o banco de dados SQLite: {erro}"
        ) from erro