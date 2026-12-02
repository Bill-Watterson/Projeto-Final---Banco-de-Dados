"""Modelo ORM que representa a tabela 'usuarios'."""

from typing import TYPE_CHECKING

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from excecoes.excecoes import DadosInvalidosError
from modelos.base import Base

if TYPE_CHECKING:
    from modelos.emprestimo import Emprestimo


class Usuario(Base):
    """Mapeia a entidade Usuario para a tabela relacional 'usuarios'."""

    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(150), nullable=False)
    matricula: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    emprestimos: Mapped[list["Emprestimo"]] = relationship(
        back_populates="usuario",
        cascade="all, delete-orphan",
    )

    def __init__(
        self,
        nome: str,
        matricula: str,
        usuario_id: int | None = None,
    ) -> None:
        """Valida e inicializa uma instância de Usuario."""
        if not nome or not nome.strip():
            raise DadosInvalidosError("O nome do usuário não pode ser vazio.")
        if not matricula or not matricula.strip():
            raise DadosInvalidosError("A matrícula do usuário não pode ser vazia.")

        dados_init: dict[str, object] = {
            "nome": nome.strip(),
            "matricula": matricula.strip(),
        }
        if usuario_id is not None:
            if usuario_id <= 0:
                raise DadosInvalidosError("O ID do usuário deve ser positivo.")
            dados_init["id"] = usuario_id

        super().__init__(**dados_init)

    def __str__(self) -> str:
        return f"[{self.id}] {self.nome} (Matrícula: {self.matricula})"