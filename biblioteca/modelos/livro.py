"""Modelo ORM que representa a tabela 'livros'."""

from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from excecoes.excecoes import DadosInvalidosError
from modelos.base import Base

if TYPE_CHECKING:
    from modelos.emprestimo import Emprestimo


class Livro(Base):
    """Mapeia a entidade Livro para a tabela relacional 'livros'."""

    __tablename__ = "livros"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(String(200), nullable=False)
    autor: Mapped[str] = mapped_column(String(150), nullable=False)
    ano: Mapped[int] = mapped_column(Integer, nullable=False)
    disponivel: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    emprestimos: Mapped[list["Emprestimo"]] = relationship(
        back_populates="livro",
        cascade="all, delete-orphan",
    )

    def __init__(
        self,
        titulo: str,
        autor: str,
        ano: int,
        disponivel: bool = True,
        livro_id: int | None = None,
    ) -> None:
        """Valida e inicializa uma instância de Livro."""
        if not titulo or not titulo.strip():
            raise DadosInvalidosError("O título do livro não pode ser vazio.")
        if not autor or not autor.strip():
            raise DadosInvalidosError("O autor do livro não pode ser vazio.")
        if ano <= 0:
            raise DadosInvalidosError("O ano de publicação deve ser positivo.")

        dados_init: dict[str, object] = {
            "titulo": titulo.strip(),
            "autor": autor.strip(),
            "ano": ano,
            "disponivel": bool(disponivel),
        }
        if livro_id is not None:
            if livro_id <= 0:
                raise DadosInvalidosError("O ID do livro deve ser positivo.")
            dados_init["id"] = livro_id

        super().__init__(**dados_init)

    def __str__(self) -> str:
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"[{self.id}] {self.titulo} - {self.autor} ({self.ano}) | {status}"