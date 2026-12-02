"""Menu de gerenciamento de Livros."""

from excecoes.excecoes import BibliotecaError
from interface.menu import Menu
from interface.telas.tela_livros import TelaLivros
from servicos.livro_servico import LivroServico


class MenuLivros(Menu):
    """Controla o fluxo de opções relacionadas a livros."""

    def __init__(self, livro_servico: LivroServico) -> None:
        """Inicializa o menu com o serviço de livros e sua tela."""
        self.__servico: LivroServico = livro_servico
        self.__tela: TelaLivros = TelaLivros()

    def exibir(self) -> None:
        """Exibe as opções de livros até o usuário retornar ao menu principal."""
        while True:
            self.__tela.exibir_cabecalho("Menu de Livros")
            print("1 - Cadastrar livro")
            print("2 - Listar livros")
            print("3 - Buscar livro por ID")
            print("4 - Remover livro")
            print("0 - Voltar")

            opcao = self.ler_opcao()
            try:
                if opcao == "1":
                    titulo, autor, ano = self.__tela.ler_dados_cadastro()
                    livro = self.__servico.cadastrar_livro(titulo, autor, ano)
                    self.__tela.exibir_mensagem(f"Livro cadastrado com sucesso: {livro}")
                elif opcao == "2":
                    livros = self.__servico.listar_livros()
                    self.__tela.exibir_livros(livros)
                elif opcao == "3":
                    livro_id = self.__tela.ler_id_livro("buscar")
                    livro = self.__servico.buscar_por_id(livro_id)
                    self.__tela.exibir_mensagem(str(livro))
                elif opcao == "4":
                    livro_id = self.__tela.ler_id_livro("remover")
                    self.__servico.remover_livro(livro_id)
                    self.__tela.exibir_mensagem("Livro removido com sucesso.")
                elif opcao == "0":
                    break
                else:
                    self.__tela.exibir_erro("Opção inválida. Tente novamente.")
            except BibliotecaError as erro:
                self.__tela.exibir_erro(str(erro))