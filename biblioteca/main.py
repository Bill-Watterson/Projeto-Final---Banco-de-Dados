"""Ponto de entrada da Quarta Versão do Sistema de Biblioteca (SQLAlchemy ORM)."""

from pathlib import Path
import sys

DIRETORIO_BASE = Path(__file__).resolve().parent
if str(DIRETORIO_BASE) not in sys.path:
    sys.path.insert(0, str(DIRETORIO_BASE))

from aplicacao import Biblioteca
from excecoes.excecoes import PersistenciaError
from interface.menus.menu_principal import MenuPrincipal
from servicos.emprestimo_servico import EmprestimoServico
from servicos.livro_servico import LivroServico
from servicos.usuario_servico import UsuarioServico


def main() -> None:
    """Inicializa a aplicação, configura o banco de dados SQLite via ORM e inicia a interface."""
    try:
        biblioteca = Biblioteca()
    except PersistenciaError as erro:
        print(f"\n[ERRO CRÍTICO DE PERSISTÊNCIA] {erro}")
        print("Verifique os arquivos na pasta 'dados/' antes de iniciar novamente.")
        return

    livro_servico = LivroServico(biblioteca)
    usuario_servico = UsuarioServico(biblioteca)
    emprestimo_servico = EmprestimoServico(biblioteca)

    menu_principal = MenuPrincipal(
        livro_servico=livro_servico,
        usuario_servico=usuario_servico,
        emprestimo_servico=emprestimo_servico,
    )
    menu_principal.exibir()


if __name__ == "__main__":
    main()