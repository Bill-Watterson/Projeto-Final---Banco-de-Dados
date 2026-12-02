"""Classe base abstrata para todos os menus da interface."""

from abc import ABC, abstractmethod


class Menu(ABC):
    """Define o contrato padrão para exibição e navegação de menus."""

    @abstractmethod
    def exibir(self) -> None:
        """Inicia o loop de interação do menu."""

    def ler_opcao(self) -> str:
        """Lê a opção digitada pelo usuário no terminal."""
        return input("\nEscolha uma opção: ").strip()