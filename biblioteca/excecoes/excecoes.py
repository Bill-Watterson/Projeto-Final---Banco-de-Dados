"""Módulo de exceções personalizadas das regras de negócio e persistência."""


class BibliotecaError(Exception):
    """Exceção base para todos os erros do sistema de biblioteca."""


# --- Exceções de Regra de Negócio ---


class EntidadeNaoEncontradaError(BibliotecaError):
    """Lançada quando um registro solicitado não existe no banco de dados."""


class EntidadeDuplicadaError(BibliotecaError):
    """Lançada ao tentar cadastrar um registro com identificador ou matrícula duplicada."""


class LivroIndisponivelError(BibliotecaError):
    """Lançada ao tentar emprestar um livro que já está emprestado."""


class EmprestimoJaDevolvidoError(BibliotecaError):
    """Lançada ao tentar registrar devolução de um empréstimo já encerrado."""


class OperacaoNaoPermitidaError(BibliotecaError):
    """Lançada quando uma ação viola restrições de integridade."""


class DadosInvalidosError(BibliotecaError):
    """Lançada quando os dados informados pelo usuário são vazios ou inválidos."""


# --- Exceções da Camada de Persistência (ORM / Banco de Dados) ---


class PersistenciaError(BibliotecaError):
    """Exceção base para falhas de persistência e comunicação com o banco de dados."""


class BancoDadosError(PersistenciaError):
    """Lançada quando ocorre falha na conexão, criação de tabelas ou transação SQL."""