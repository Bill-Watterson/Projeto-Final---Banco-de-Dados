"""Camada da Aplicação: coordena a inicialização do banco e o acesso às sessões ORM."""

from sqlalchemy.orm import Session

from persistencia.banco import inicializar_banco
from persistencia.sessao import criar_sessao


class Biblioteca:
    """Classe central da aplicação responsável por preparar o banco e fornecer sessões."""

    def __init__(self) -> None:
        """Inicializa o banco de dados relacional criando as tabelas necessárias."""
        inicializar_banco()

    def criar_sessao(self) -> Session:
        """Retorna uma nova sessão ORM para execução de operações pelos serviços."""
        return criar_sessao()