"""Classe base para entrada e exibição de mensagens nas telas do terminal."""

from excecoes.excecoes import DadosInvalidosError


class Tela:
    """Fornece utilitários comuns de leitura e apresentação de mensagens."""

    def exibir_cabecalho(self, titulo: str) -> None:
        """Exibe um cabeçalho formatado no terminal."""
        print("\n" + "=" * 50)
        print(f" {titulo.upper()}")
        print("=" * 50)

    def exibir_mensagem(self, mensagem: str) -> None:
        """Exibe uma mensagem informativa ao usuário."""
        print(f"\n[INFO] {mensagem}")

    def exibir_erro(self, mensagem: str) -> None:
        """Exibe uma mensagem de erro amigável ao usuário."""
        print(f"\n[ERRO] {mensagem}")

    def ler_texto(self, rotulo: str) -> str:
        """Lê uma string não vazia do usuário."""
        valor = input(f"{rotulo}: ").strip()
        if not valor:
            raise DadosInvalidosError(f"O campo '{rotulo}' é obrigatório.")
        return valor

    def ler_inteiro(self, rotulo: str) -> int:
        """Lê um número inteiro do usuário com tratamento de entrada inválida."""
        valor_str = input(f"{rotulo}: ").strip()
        try:
            return int(valor_str)
        except ValueError as erro:
            raise DadosInvalidosError(
                f"O campo '{rotulo}' deve ser um número inteiro válido."
            ) from erro