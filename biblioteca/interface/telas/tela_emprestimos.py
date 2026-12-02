"""Tela responsável pela interação com o usuário para Empréstimos e Devoluções."""

from .tela import Tela
from modelos.emprestimo import Emprestimo


class TelaEmprestimos(Tela):
    """Coleta dados de entrada e exibe informações de empréstimos."""

    def ler_dados_emprestimo(self) -> tuple[int, int]:
        """Solicita o ID do usuário e o ID do livro para registrar empréstimo."""
        self.exibir_cabecalho("Realizar Empréstimo")
        usuario_id = self.ler_inteiro("ID do usuário")
        livro_id = self.ler_inteiro("ID do livro")
        return usuario_id, livro_id

    def ler_id_emprestimo(self) -> int:
        """Solicita o ID do empréstimo para registrar devolução."""
        self.exibir_cabecalho("Registrar Devolução")
        return self.ler_inteiro("ID do empréstimo")

    def exibir_emprestimos(self, emprestimos: list[Emprestimo], titulo: str = "Empréstimos") -> None:
        """Exibe a lista formatada de empréstimos."""
        self.exibir_cabecalho(titulo)
        if not emprestimos:
            self.exibir_mensagem("Nenhum empréstimo encontrado.")
            return
        for emprestimo in emprestimos:
            print(f"  {emprestimo}")