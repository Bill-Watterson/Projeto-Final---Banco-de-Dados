"""Menu de gerenciamento de Usuários."""

from excecoes.excecoes import BibliotecaError
from interface.menu import Menu
from interface.telas.tela_usuarios import TelaUsuarios
from servicos.usuario_servico import UsuarioServico


class MenuUsuarios(Menu):
    """Controla o fluxo de opções relacionadas a usuários."""

    def __init__(self, usuario_servico: UsuarioServico) -> None:
        """Inicializa o menu com o serviço de usuários e sua tela."""
        self.__servico: UsuarioServico = usuario_servico
        self.__tela: TelaUsuarios = TelaUsuarios()

    def exibir(self) -> None:
        """Exibe as opções de usuários até o usuário retornar ao menu principal."""
        while True:
            self.__tela.exibir_cabecalho("Menu de Usuários")
            print("1 - Cadastrar usuário")
            print("2 - Listar usuários")
            print("3 - Buscar usuário por ID")
            print("4 - Remover usuário")
            print("0 - Voltar")

            opcao = self.ler_opcao()
            try:
                if opcao == "1":
                    nome, matricula = self.__tela.ler_dados_cadastro()
                    usuario = self.__servico.cadastrar_usuario(nome, matricula)
                    self.__tela.exibir_mensagem(f"Usuário cadastrado com sucesso: {usuario}")
                elif opcao == "2":
                    usuarios = self.__servico.listar_usuarios()
                    self.__tela.exibir_usuarios(usuarios)
                elif opcao == "3":
                    usuario_id = self.__tela.ler_id_usuario("buscar")
                    usuario = self.__servico.buscar_por_id(usuario_id)
                    self.__tela.exibir_mensagem(str(usuario))
                elif opcao == "4":
                    usuario_id = self.__tela.ler_id_usuario("remover")
                    self.__servico.remover_usuario(usuario_id)
                    self.__tela.exibir_mensagem("Usuário removido com sucesso.")
                elif opcao == "0":
                    break
                else:
                    self.__tela.exibir_erro("Opção inválida. Tente novamente.")
            except BibliotecaError as erro:
                self.__tela.exibir_erro(str(erro))