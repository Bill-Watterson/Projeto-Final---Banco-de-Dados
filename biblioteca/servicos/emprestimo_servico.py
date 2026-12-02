"""Camada de serviços responsável pelas regras de negócio e persistência ORM de Empréstimos."""

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import joinedload

from aplicacao import Biblioteca
from excecoes.excecoes import (
    BancoDadosError,
    EmprestimoJaDevolvidoError,
    EntidadeNaoEncontradaError,
    LivroIndisponivelError,
)
from modelos.emprestimo import Emprestimo
from modelos.livro import Livro
from modelos.usuario import Usuario


class EmprestimoServico:
    """Coordena empréstimos e devoluções aplicando regras de negócio via SQLAlchemy."""

    def __init__(self, biblioteca: Biblioteca) -> None:
        """Inicializa o serviço recebendo a referência da aplicação."""
        self.__biblioteca: Biblioteca = biblioteca

    def realizar_emprestimo(self, usuario_id: int, livro_id: int) -> Emprestimo:
        """Valida usuário e livro, cria o empréstimo e atualiza a disponibilidade no banco."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                usuario = sessao.scalars(
                    select(Usuario).where(Usuario.id == usuario_id)
                ).first()
                if usuario is None:
                    raise EntidadeNaoEncontradaError(
                        f"Usuário com ID {usuario_id} não encontrado."
                    )

                livro = sessao.scalars(
                    select(Livro).where(Livro.id == livro_id)
                ).first()
                if livro is None:
                    raise EntidadeNaoEncontradaError(
                        f"Livro com ID {livro_id} não encontrado."
                    )

                if not livro.disponivel:
                    raise LivroIndisponivelError(
                        f"O livro '{livro.titulo}' (ID {livro.id}) já está emprestado."
                    )

                emprestimo = Emprestimo(usuario=usuario, livro=livro)
                livro.disponivel = False

                sessao.add(emprestimo)
                sessao.commit()
                return emprestimo
            except SQLAlchemyError as erro:
                sessao.rollback()
                raise BancoDadosError(f"Erro ao registrar empréstimo: {erro}") from erro

    def devolver_livro(self, emprestimo_id: int) -> Emprestimo:
        """Registra a devolução de um empréstimo ativo e libera o livro no banco."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                consulta = (
                    select(Emprestimo)
                    .options(
                        joinedload(Emprestimo.usuario),
                        joinedload(Emprestimo.livro),
                    )
                    .where(Emprestimo.id == emprestimo_id)
                )
                emprestimo = sessao.scalars(consulta).first()
                if emprestimo is None:
                    raise EntidadeNaoEncontradaError(
                        f"Empréstimo com ID {emprestimo_id} não encontrado."
                    )

                if not emprestimo.ativo:
                    raise EmprestimoJaDevolvidoError(
                        f"O empréstimo ID {emprestimo_id} já foi devolvido anteriormente."
                    )

                emprestimo.registrar_devolucao()
                emprestimo.livro.disponivel = True
                sessao.commit()
                return emprestimo
            except SQLAlchemyError as erro:
                sessao.rollback()
                raise BancoDadosError(f"Erro ao registrar devolução: {erro}") from erro

    def listar_emprestimos(self) -> list[Emprestimo]:
        """Retorna todo o histórico de empréstimos com usuário e livro carregados."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                consulta = (
                    select(Emprestimo)
                    .options(
                        joinedload(Emprestimo.usuario),
                        joinedload(Emprestimo.livro),
                    )
                    .order_by(Emprestimo.id)
                )
                return list(sessao.scalars(consulta).all())
            except SQLAlchemyError as erro:
                raise BancoDadosError(f"Erro ao listar empréstimos: {erro}") from erro

    def listar_emprestimos_ativos(self) -> list[Emprestimo]:
        """Retorna apenas os empréstimos atualmente ativos."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                consulta = (
                    select(Emprestimo)
                    .options(
                        joinedload(Emprestimo.usuario),
                        joinedload(Emprestimo.livro),
                    )
                    .where(Emprestimo.ativo.is_(True))
                    .order_by(Emprestimo.id)
                )
                return list(sessao.scalars(consulta).all())
            except SQLAlchemyError as erro:
                raise BancoDadosError(f"Erro ao listar empréstimos ativos: {erro}") from erro