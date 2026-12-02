# Sistema de Gerenciamento de Biblioteca — Projeto de Dados Final e Planejamento POO

Evolução do banco de dados relacional do **Sistema de Gerenciamento de Biblioteca**, ampliando o modelo de dados para suportar categorização temática, controle de prazos e status de atraso, ampliação da massa de testes para **3.200 registros**, relatórios analíticos em SQL e planejamento da versão final em Programação Orientada a Objetos (POO).

📄 **Documentação Completa:** [Acesse aqui o Relatório de Evolução do Projeto (relatorios.pdf)](relatorios.pdf)

---

## 1. Identificação do Grupo e Estudo de Caso

- **Estudo de Caso:** Sistema de Gerenciamento de Biblioteca
- **Integrantes do Grupo:**
  - Rafael Philipe dos Santos Silva
  - Marcos Davi Fernandes de Lima e Silva

---

## 2. Descrição Resumida do Sistema

O **Sistema de Gerenciamento de Biblioteca** controla o acervo bibliográfico, o cadastro de leitores e o ciclo completo de circulação de exemplares (empréstimos e devoluções) de uma biblioteca acadêmica. O sistema garante integridade referencial, controle automatizado de disponibilidade, rastreabilidade histórica das movimentações e geração de relatórios gerenciais para apoiar decisões administrativas e de aquisição de acervo.

---

## 3. Informações do Banco de Dados

- **SGBD Utilizado:** SQLite 3 (integrado à aplicação Python via SQLAlchemy 2.0 ORM)
- **Nome do Banco de Dados:** `biblioteca.db` (armazenado em `dados/biblioteca.db`)
- **Quantidade de Tabelas:** 4 tabelas (`categorias`, `livros`, `usuarios` e `emprestimos`)

### Principais Entidades e Relacionamentos

- **`categorias` (1) $\rightarrow$ (N) `livros`:** Classifica os exemplares por área do conhecimento. Cada livro pertence obrigatoriamente a uma única categoria (`livros.categoria_id` $\rightarrow$ `categorias.id`).
- **`usuarios` (1) $\rightarrow$ (N) `emprestimos`:** Registra os leitores (`ALUNO`, `PROFESSOR`, `FUNCIONARIO`) e sua situação cadastral (`ativo`). Um usuário pode realizar vários empréstimos ao longo do tempo (`emprestimos.usuario_id` $\rightarrow$ `usuarios.id`).
- **`livros` (1) $\rightarrow$ (N) `emprestimos`:** Controla os exemplares do acervo e sua disponibilidade atual (`disponivel`). Um livro pode participar de múltiplos registros históricos de empréstimo (`emprestimos.livro_id` $\rightarrow$ `livros.id`).

---

## 4. Diagrama Entidade-Relacionamento (DER) Atualizado

```mermaid
erDiagram
    CATEGORIAS ||--o{ LIVROS : "classifica"
    USUARIOS ||--o{ EMPRESTIMOS : "realiza"
    LIVROS ||--o{ EMPRESTIMOS : "participa de"

    CATEGORIAS {
        INTEGER id PK "Chave primária (autoincremento)"
        VARCHAR nome UK "Único, não nulo"
        VARCHAR descricao "Descrição da área temática"
    }

    LIVROS {
        INTEGER id PK "Chave primária (autoincremento)"
        VARCHAR titulo "Não nulo"
        VARCHAR autor "Não nulo"
        INTEGER ano "Não nulo (CHECK > 0)"
        BOOLEAN disponivel "Padrão: 1 (Disponível)"
        INTEGER categoria_id FK "Referência para categorias.id"
        VARCHAR data_cadastro "Data e hora de cadastro"
    }

    USUARIOS {
        INTEGER id PK "Chave primária (autoincremento)"
        VARCHAR nome "Não nulo"
        VARCHAR matricula UK "Único, não nulo"
        VARCHAR tipo_usuario "ALUNO | PROFESSOR | FUNCIONARIO"
        BOOLEAN ativo "Padrão: 1 (Ativo)"
        VARCHAR data_cadastro "Data e hora de cadastro"
    }

    EMPRESTIMOS {
        INTEGER id PK "Chave primária (autoincremento)"
        INTEGER usuario_id FK "Referência para usuarios.id"
        INTEGER livro_id FK "Referência para livros.id"
        VARCHAR data_emprestimo "Data e hora de retirada"
        VARCHAR data_prevista_devolucao "Prazo previsto (+14 dias)"
        VARCHAR data_devolucao "Nulo enquanto em aberto"
        BOOLEAN ativo "1 = Em aberto | 0 = Encerrado"
        VARCHAR status "ATIVO | DEVOLVIDO | ATRASADO"
    }
```

---

## 5. Massa de Dados de Teste

Os registros iniciais da etapa anterior foram preservados nos primeiros IDs de cada entidade e ampliados de forma determinística via SQL (`WITH RECURSIVE`) no script `database.sql`, totalizando **3.200 registros**:

| Tabela | Registros Preservados | Registros Ampliados | Total de Registros |
| :--- | :---: | :---: | :---: |
| `categorias` | 10 | 0 | **10** |
| `usuarios` | 10 | 340 | **350** |
| `livros` | 10 | 630 | **640** |
| `emprestimos` | — | 2.200 | **2.200** |
| **TOTAL GERAL** | **30** | **3.170** | **3.200** |

### Uso de Inteligência Artificial na Elaboração dos Dados
Ferramentas de Inteligência Artificial foram utilizadas como apoio para definir a distribuição estatística entre as entidades e estruturar as consultas geradoras da massa de dados fictícios (nomes completos, títulos técnicos/literários e intervalos cronológicos entre 2025 e 2026). Após a geração, a equipe validou manualmente a tipagem, a unicidade de matrículas e categorias, as restrições `CHECK`, a integridade de 100% das chaves estrangeiras e a sincronização exata entre os 80 empréstimos em aberto (`ativo = 1`) e os 80 livros marcados como indisponíveis (`disponivel = 0`).

---

## 6. Relatórios Propostos

As consultas SQL completas encontram-se detalhadas no arquivo [relatorios.pdf](relatorios.pdf):

1. **Desempenho do Acervo e Empréstimos por Categoria:** Agrupa o acervo por categoria temática, exibindo total de livros, exemplares disponíveis e volume histórico de empréstimos para apoiar decisões de compra.
2. **Evolução Mensal de Empréstimos e Pontualidade nas Devoluções:** Analisa a sazonalidade das retiradas mês a mês (`AAAA-MM`) e compara devoluções dentro do prazo previsto versus ocorrências com atraso.
3. **Ranking de Leitores Mais Ativos e Pendências Atuais:** Lista os 20 usuários com maior histórico de utilização da biblioteca, detalhando perfil institucional (`tipo_usuario`) e pendências em aberto.
4. **Empréstimos em Atraso Detalhados para Cobrança:** Relaciona todos os empréstimos vencidos (`status = 'ATRASADO'`) ordenados pela data prevista mais antiga, auxiliando na recuperação de exemplares.

---

## 7. Resumo das Funcionalidades Previstas para a Versão Final em POO

Para a entrega final da disciplina de Programação Orientada a Objetos, a arquitetura em camadas (`modelos/`, `persistencia/`, `servicos/`, `excecoes/` e `interface/`) será expandida com:

- **Gerenciamento de Categorias:** CRUD completo de categorias temáticas mapeadas via `Categoria` no SQLAlchemy ORM.
- **Cadastro e Filtragem Avançada:** Vínculo obrigatório de livros a uma categoria, filtros de busca por categoria/título e controle de perfil (`ALUNO`, `PROFESSOR`, `FUNCIONARIO`) e ativação/inativação de usuários.
- **Controle de Prazos e Status Automatizado:** Cálculo automático de `data_prevista_devolucao` (+14 dias), bloqueio de empréstimos para usuários inativos ou livros indisponíveis e atualização automática de empréstimos vencidos para `ATRASADO` na inicialização do sistema.
- **Módulo de Relatórios Gerenciais:** Implementação de `RelatorioServico`, `MenuRelatorios` e `TelaRelatorios` para execução e exibição dos 4 relatórios SQL diretamente na interface de terminal.

---

## 8. Arquivos Disponíveis no Repositório

- **`README.md`:** Documentação geral atualizada do projeto de dados e planejamento POO.
- **`database.sql`:** Script SQL completo para criação das tabelas, índices, restrições de integridade e inserção dos 3.200 registros.
- **`relatorios.pdf`:** Relatório técnico contendo a análise do modelo, modificações propostas, DER atualizado, massa de dados, consultas SQL e escopo final em POO.
- **Código-fonte da aplicação Python (`modelos/`, `persistencia/`, `servicos/`, `excecoes/`, `interface/`, `aplicacao.py`, `main.py`, `requirements.txt`):** Implementação da camada de persistência ORM e interface CLI.

---

## 9. Instruções para Executar o Script SQL

### Pré-requisitos
- **SQLite 3** instalado (ou Python 3.10+, que já inclui o módulo nativo `sqlite3`).

### Opção 1 — Via linha de comando do SQLite 3
Na raiz do repositório, execute o comando abaixo para criar e popular o banco a partir de um arquivo vazio:

```bash
sqlite3 dados/biblioteca.db < database.sql
```

### Opção 2 — Via Python (sem precisar instalar o executável `sqlite3`)
```bash
python -c "import sqlite3; conn = sqlite3.connect('dados/biblioteca.db'); conn.executescript(open('database.sql', encoding='utf-8').read()); conn.close(); print('Banco criado com 3.200 registros!')"
```
