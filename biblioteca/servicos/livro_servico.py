"""Camada de serviços responsável pelas regras de negócio e persistência ORM de Livros."""

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from aplicacao import Biblioteca
from excecoes.excecoes import (
    BancoDadosError,
    EntidadeDuplicadaError,
    EntidadeNaoEncontradaError,
    OperacaoNaoPermitidaError,
)
from modelos.emprestimo import Emprestimo
from modelos.livro import Livro


class LivroServico:
    """Executa operações CRUD e validações de negócio para livros via SQLAlchemy."""

    def __init__(self, biblioteca: Biblioteca) -> None:
        """Inicializa o serviço recebendo a referência da aplicação."""
        self.__biblioteca: Biblioteca = biblioteca

    def cadastrar_livro(
        self,
        titulo: str,
        autor: str,
        ano: int,
        livro_id: int | None = None,
    ) -> Livro:
        """Valida, persiste no banco SQLite e retorna o novo livro cadastrado."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                if livro_id is not None:
                    existente = sessao.scalars(
                        select(Livro).where(Livro.id == livro_id)
                    ).first()
                    if existente is not None:
                        raise EntidadeDuplicadaError(
                            f"Já existe um livro cadastrado com o ID {livro_id}."
                        )

                livro = Livro(
                    titulo=titulo,
                    autor=autor,
                    ano=ano,
                    disponivel=True,
                    livro_id=livro_id,
                )
                sessao.add(livro)
                sessao.commit()
                return livro
            except SQLAlchemyError as erro:
                sessao.rollback()
                raise BancoDadosError(f"Erro ao cadastrar livro no banco: {erro}") from erro

    def listar_livros(self) -> list[Livro]:
        """Consulta e retorna todos os livros cadastrados no banco de dados."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                consulta = select(Livro).order_by(Livro.id)
                return list(sessao.scalars(consulta).all())
            except SQLAlchemyError as erro:
                raise BancoDadosError(f"Erro ao listar livros: {erro}") from erro

    def buscar_por_id(self, livro_id: int) -> Livro:
        """Busca um livro pelo ID ou lança exceção caso não seja encontrado."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                consulta = select(Livro).where(Livro.id == livro_id)
                livro = sessao.scalars(consulta).first()
                if livro is None:
                    raise EntidadeNaoEncontradaError(
                        f"Livro com ID {livro_id} não encontrado."
                    )
                return livro
            except SQLAlchemyError as erro:
                raise BancoDadosError(f"Erro ao buscar livro: {erro}") from erro

    def remover_livro(self, livro_id: int) -> None:
        """Remove um livro do banco desde que não esteja emprestado nem possua histórico."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                livro = sessao.scalars(select(Livro).where(Livro.id == livro_id)).first()
                if livro is None:
                    raise EntidadeNaoEncontradaError(
                        f"Livro com ID {livro_id} não encontrado."
                    )

                if not livro.disponivel:
                    raise OperacaoNaoPermitidaError(
                        "Não é possível remover um livro que está atualmente emprestado."
                    )

                emprestimo_vinculado = sessao.scalars(
                    select(Emprestimo).where(Emprestimo.livro_id == livro.id)
                ).first()
                if emprestimo_vinculado is not None:
                    raise OperacaoNaoPermitidaError(
                        "Não é possível remover um livro que possui histórico de empréstimos."
                    )

                sessao.delete(livro)
                sessao.commit()
            except SQLAlchemyError as erro:
                sessao.rollback()
                raise BancoDadosError(f"Erro ao remover livro: {erro}") from erro