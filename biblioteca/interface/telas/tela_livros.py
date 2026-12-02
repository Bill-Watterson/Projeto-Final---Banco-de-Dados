"""Tela responsável pela interação com o usuário para operações de Livros."""

from .tela import Tela
from modelos.livro import Livro


class TelaLivros(Tela):
    """Coleta dados de entrada e exibe informações relacionadas a livros."""

    def ler_dados_cadastro(self) -> tuple[str, str, int]:
        """Solicita título, autor e ano para cadastrar um livro."""
        self.exibir_cabecalho("Cadastrar Novo Livro")
        titulo = self.ler_texto("Título")
        autor = self.ler_texto("Autor")
        ano = self.ler_inteiro("Ano de publicação")
        return titulo, autor, ano

    def ler_id_livro(self, acao: str = "consultar") -> int:
        """Solicita o ID de um livro para busca ou remoção."""
        return self.ler_inteiro(f"ID do livro para {acao}")

    def exibir_livros(self, livros: list[Livro]) -> None:
        """Exibe a lista formatada de livros."""
        self.exibir_cabecalho("Acervo de Livros")
        if not livros:
            self.exibir_mensagem("Nenhum livro cadastrado no momento.")
            return
        for livro in livros:
            print(f"  {livro}")