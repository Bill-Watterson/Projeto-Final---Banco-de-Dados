"""Camada de serviços responsável pelas regras de negócio e persistência ORM de Usuários."""

from sqlalchemy import func, select
from sqlalchemy.exc import SQLAlchemyError

from aplicacao import Biblioteca
from excecoes.excecoes import (
    BancoDadosError,
    EntidadeDuplicadaError,
    EntidadeNaoEncontradaError,
    OperacaoNaoPermitidaError,
)
from modelos.emprestimo import Emprestimo
from modelos.usuario import Usuario


class UsuarioServico:
    """Executa operações CRUD e validações de negócio para usuários via SQLAlchemy."""

    def __init__(self, biblioteca: Biblioteca) -> None:
        """Inicializa o serviço recebendo a referência da aplicação."""
        self.__biblioteca: Biblioteca = biblioteca

    def cadastrar_usuario(
        self,
        nome: str,
        matricula: str,
        usuario_id: int | None = None,
    ) -> Usuario:
        """Valida unicidade da matrícula, persiste no banco e retorna o novo usuário."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                matricula_limpa = matricula.strip()
                consulta_matricula = select(Usuario).where(
                    func.lower(Usuario.matricula) == matricula_limpa.lower()
                )
                if sessao.scalars(consulta_matricula).first() is not None:
                    raise EntidadeDuplicadaError(
                        f"Já existe um usuário cadastrado com a matrícula '{matricula_limpa}'."
                    )

                if usuario_id is not None:
                    existente = sessao.scalars(
                        select(Usuario).where(Usuario.id == usuario_id)
                    ).first()
                    if existente is not None:
                        raise EntidadeDuplicadaError(
                            f"Já existe um usuário cadastrado com o ID {usuario_id}."
                        )

                usuario = Usuario(
                    nome=nome,
                    matricula=matricula_limpa,
                    usuario_id=usuario_id,
                )
                sessao.add(usuario)
                sessao.commit()
                return usuario
            except SQLAlchemyError as erro:
                sessao.rollback()
                raise BancoDadosError(f"Erro ao cadastrar usuário no banco: {erro}") from erro

    def listar_usuarios(self) -> list[Usuario]:
        """Consulta e retorna todos os usuários cadastrados no banco de dados."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                consulta = select(Usuario).order_by(Usuario.id)
                return list(sessao.scalars(consulta).all())
            except SQLAlchemyError as erro:
                raise BancoDadosError(f"Erro ao listar usuários: {erro}") from erro

    def buscar_por_id(self, usuario_id: int) -> Usuario:
        """Busca um usuário pelo ID ou lança exceção caso não seja encontrado."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                consulta = select(Usuario).where(Usuario.id == usuario_id)
                usuario = sessao.scalars(consulta).first()
                if usuario is None:
                    raise EntidadeNaoEncontradaError(
                        f"Usuário com ID {usuario_id} não encontrado."
                    )
                return usuario
            except SQLAlchemyError as erro:
                raise BancoDadosError(f"Erro ao buscar usuário: {erro}") from erro

    def remover_usuario(self, usuario_id: int) -> None:
        """Remove um usuário desde que não possua empréstimos registrados."""
        with self.__biblioteca.criar_sessao() as sessao:
            try:
                usuario = sessao.scalars(
                    select(Usuario).where(Usuario.id == usuario_id)
                ).first()
                if usuario is None:
                    raise EntidadeNaoEncontradaError(
                        f"Usuário com ID {usuario_id} não encontrado."
                    )

                emprestimo_vinculado = sessao.scalars(
                    select(Emprestimo).where(Emprestimo.usuario_id == usuario.id)
                ).first()
                if emprestimo_vinculado is not None:
                    raise OperacaoNaoPermitidaError(
                        "Não é possível remover um usuário que possui empréstimos registrados."
                    )

                sessao.delete(usuario)
                sessao.commit()
            except SQLAlchemyError as erro:
                sessao.rollback()
                raise BancoDadosError(f"Erro ao remover usuário: {erro}") from erro