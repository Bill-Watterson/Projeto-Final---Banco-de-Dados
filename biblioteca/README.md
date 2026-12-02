# Sistema de Gerenciamento de Biblioteca (v4 — Persistência com SQLAlchemy ORM)

Evolução do **Sistema de Gerenciamento de Biblioteca** (quarta versão), substituindo a persistência em arquivos JSON por um banco de dados relacional **SQLite** gerenciado via **SQLAlchemy 2.0 ORM**, preservando a arquitetura em camadas, a interface de terminal e todas as regras de negócio das versões anteriores.

---

## 1. Integrantes do Grupo

Marcos Davi Fernandes de Lima e Silva
Rafael Philipe dos Santos Silva

---

## 2. Descrição do Estudo de Caso

O sistema realiza o controle de acervo, leitores e circulação de exemplares de uma biblioteca, garantindo integridade referencial e persistência dos dados entre diferentes execuções:

* **Livros:** Cadastro, listagem, consulta por ID e remoção do acervo.
* **Usuários:** Cadastro com validação de matrícula única (*case-insensitive*), listagem, consulta por ID e remoção.
* **Empréstimos e Devoluções:** Registro de retirada (atualizando automaticamente a disponibilidade do livro), registro de devolução com data e hora, listagem de empréstimos ativos e histórico completo.

### Regras de Negócio
* Não é permitido cadastrar dois usuários com a mesma matrícula.
* Um livro emprestado (`disponivel = False`) não pode ser emprestado novamente enquanto não houver o registro de sua devolução.
* Não é permitido registrar devolução de um empréstimo já encerrado.
* Livros emprestados ou vinculados a histórico de empréstimos não podem ser removidos.
* Usuários que possuem empréstimos registrados não podem ser removidos.

---

## 3. Instalação e Execução

### Pré-requisitos
* **Python 3.10** ou superior instalado.

### Passo a passo

1. **Clone o repositório e acesse a pasta do projeto:**
   ```bash
   git clone <url-do-repositorio>
   cd biblioteca
