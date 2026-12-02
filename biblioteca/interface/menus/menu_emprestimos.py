"""Menu de gerenciamento de Empréstimos e Devoluções."""

from excecoes.excecoes import BibliotecaError
from interface.menu import Menu
from interface.telas.tela_emprestimos import TelaEmprestimos
from servicos.emprestimo_servico import EmprestimoServico


class MenuEmprestimos(Menu):
    """Controla o fluxo de opções relacionadas a empréstimos."""

    def __init__(self, emprestimo_servico: EmprestimoServico) -> None:
        """Inicializa o menu com o serviço de empréstimos e sua tela."""
        self.__servico: EmprestimoServico = emprestimo_servico
        self.__tela: TelaEmprestimos = TelaEmprestimos()

    def exibir(self) -> None:
        """Exibe as opções de empréstimos até o usuário retornar ao menu principal."""
        while True:
            self.__tela.exibir_cabecalho("Menu de Empréstimos")
            print("1 - Realizar empréstimo")
            print("2 - Registrar devolução")
            print("3 - Listar empréstimos ativos")
            print("4 - Listar histórico completo de empréstimos")
            print("0 - Voltar")

            opcao = self.ler_opcao()
            try:
                if opcao == "1":
                    usuario_id, livro_id = self.__tela.ler_dados_emprestimo()
                    emprestimo = self.__servico.realizar_emprestimo(usuario_id, livro_id)
                    self.__tela.exibir_mensagem(
                        f"Empréstimo realizado com sucesso: {emprestimo}"
                    )
                elif opcao == "2":
                    emprestimo_id = self.__tela.ler_id_emprestimo()
                    emprestimo = self.__servico.devolver_livro(emprestimo_id)
                    self.__tela.exibir_mensagem(
                        f"Devolução registrada com sucesso: {emprestimo}"
                    )
                elif opcao == "3":
                    ativos = self.__servico.listar_emprestimos_ativos()
                    self.__tela.exibir_emprestimos(ativos, "Empréstimos Ativos")
                elif opcao == "4":
                    todos = self.__servico.listar_emprestimos()
                    self.__tela.exibir_emprestimos(todos, "Histórico de Empréstimos")
                elif opcao == "0":
                    break
                else:
                    self.__tela.exibir_erro("Opção inválida. Tente novamente.")
            except BibliotecaError as erro:
                self.__tela.exibir_erro(str(erro))