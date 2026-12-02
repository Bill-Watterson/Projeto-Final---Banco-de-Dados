"""Menu principal do sistema de biblioteca."""

from interface.menu import Menu
from interface.menus.menu_emprestimos import MenuEmprestimos
from interface.menus.menu_livros import MenuLivros
from interface.menus.menu_usuarios import MenuUsuarios
from interface.telas.tela import Tela
from servicos.emprestimo_servico import EmprestimoServico
from servicos.livro_servico import LivroServico
from servicos.usuario_servico import UsuarioServico


class MenuPrincipal(Menu):
    """Orquestra a navegação entre os submenus de Livros, Usuários e Empréstimos."""

    def __init__(
        self,
        livro_servico: LivroServico,
        usuario_servico: UsuarioServico,
        emprestimo_servico: EmprestimoServico,
    ) -> None:
        """Inicializa o menu principal e instancia os submenus."""
        self.__tela: Tela = Tela()
        self.__menu_livros: MenuLivros = MenuLivros(livro_servico)
        self.__menu_usuarios: MenuUsuarios = MenuUsuarios(usuario_servico)
        self.__menu_emprestimos: MenuEmprestimos = MenuEmprestimos(emprestimo_servico)

    def exibir(self) -> None:
        """Executa o loop principal da interface até o encerramento."""
        while True:
            self.__tela.exibir_cabecalho("Sistema de Biblioteca")
            print("1 - Gerenciar Livros")
            print("2 - Gerenciar Usuários")
            print("3 - Gerenciar Empréstimos")
            print("0 - Sair")

            opcao = self.ler_opcao()
            if opcao == "1":
                self.__menu_livros.exibir()
            elif opcao == "2":
                self.__menu_usuarios.exibir()
            elif opcao == "3":
                self.__menu_emprestimos.exibir()
            elif opcao == "0":
                self.__tela.exibir_mensagem("Encerrando o sistema. Dados salvos no banco de dados.")
                break
            else:
                self.__tela.exibir_erro("Opção inválida. Tente novamente.")