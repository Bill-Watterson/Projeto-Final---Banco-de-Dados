"""Modelo ORM que representa a tabela 'emprestimos' e seus relacionamentos."""

from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from excecoes.excecoes import DadosInvalidosError
from modelos.base import Base
from modelos.livro import Livro
from modelos.usuario import Usuario


class Emprestimo(Base):
    """Mapeia a entidade Emprestimo associando Usuario e Livro via chaves estrangeiras."""

    __tablename__ = "emprestimos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livros.id"), nullable=False)
    data_emprestimo: Mapped[str] = mapped_column(String(30), nullable=False)
    data_devolucao: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    usuario: Mapped["Usuario"] = relationship(back_populates="emprestimos")
    livro: Mapped["Livro"] = relationship(back_populates="emprestimos")

    def __init__(
        self,
        usuario: Usuario,
        livro: Livro,
        data_emprestimo: Optional[str] = None,
        data_devolucao: Optional[str] = None,
        ativo: bool = True,
        emprestimo_id: int | None = None,
    ) -> None:
        """Valida e inicializa uma instância de Emprestimo."""
        if not isinstance(usuario, Usuario):
            raise DadosInvalidosError("Um empréstimo exige um objeto Usuario válido.")
        if not isinstance(livro, Livro):
            raise DadosInvalidosError("Um empréstimo exige um objeto Livro válido.")

        data_retirada = (
            data_emprestimo
            if data_emprestimo
            else datetime.now().strftime("%Y-%m-%d %H:%M")
        )

        dados_init: dict[str, object] = {
            "usuario": usuario,
            "livro": livro,
            "data_emprestimo": data_retirada,
            "data_devolucao": data_devolucao,
            "ativo": bool(ativo),
        }
        if emprestimo_id is not None:
            if emprestimo_id <= 0:
                raise DadosInvalidosError("O ID do empréstimo deve ser positivo.")
            dados_init["id"] = emprestimo_id

        super().__init__(**dados_init)

    def registrar_devolucao(self) -> None:
        """Marca o empréstimo como devolvido e registra a data/hora atual."""
        self.ativo = False
        self.data_devolucao = datetime.now().strftime("%Y-%m-%d %H:%M")

    def __str__(self) -> str:
        situacao = (
            "Ativo"
            if self.ativo
            else f"Devolvido em {self.data_devolucao}"
        )
        return (
            f"[{self.id}] Livro: '{self.livro.titulo}' (ID {self.livro.id}) | "
            f"Usuário: {self.usuario.nome} (ID {self.usuario.id}) | "
            f"Retirada: {self.data_emprestimo} | {situacao}"
        )