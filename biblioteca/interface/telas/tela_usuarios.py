"""Tela responsável pela interação com o usuário para operações de Usuários."""

from .tela import Tela
from modelos.usuario import Usuario


class TelaUsuarios(Tela):
    """Coleta dados de entrada e exibe informações relacionadas a usuários."""

    def ler_dados_cadastro(self) -> tuple[str, str]:
        """Solicita nome e matrícula para cadastrar um usuário."""
        self.exibir_cabecalho("Cadastrar Novo Usuário")
        nome = self.ler_texto("Nome completo")
        matricula = self.ler_texto("Matrícula")
        return nome, matricula

    def ler_id_usuario(self, acao: str = "consultar") -> int:
        """Solicita o ID de um usuário para busca ou remoção."""
        return self.ler_inteiro(f"ID do usuário para {acao}")

    def exibir_usuarios(self, usuarios: list[Usuario]) -> None:
        """Exibe a lista formatada de usuários."""
        self.exibir_cabecalho("Usuários Cadastrados")
        if not usuarios:
            self.exibir_mensagem("Nenhum usuário cadastrado no momento.")
            return
        for usuario in usuarios:
            print(f"  {usuario}")