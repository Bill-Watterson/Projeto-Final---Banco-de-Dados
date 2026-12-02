-- ============================================================================
-- PROJETO DE DADOS FINAL - SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
-- SGBD: SQLite 3
-- Total de registros gerados: 3.200 (10 categorias, 350 usuarios, 640 livros, 2.200 emprestimos)
-- ============================================================================

PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS emprestimos;
DROP TABLE IF EXISTS livros;
DROP TABLE IF EXISTS usuarios;
DROP TABLE IF EXISTS categorias;

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- ----------------------------------------------------------------------------
-- 1. CRIACAO DAS TABELAS E RESTRICOES DE INTEGRIDADE
-- ----------------------------------------------------------------------------

CREATE TABLE categorias (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL UNIQUE,
    descricao VARCHAR(255)
);

CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(150) NOT NULL,
    matricula VARCHAR(50) NOT NULL UNIQUE,
    tipo_usuario VARCHAR(20) NOT NULL DEFAULT 'ALUNO'
        CHECK (tipo_usuario IN ('ALUNO', 'PROFESSOR', 'FUNCIONARIO')),
    ativo BOOLEAN NOT NULL DEFAULT 1
        CHECK (ativo IN (0, 1)),
    data_cadastro VARCHAR(30) NOT NULL
);

CREATE TABLE livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(200) NOT NULL,
    autor VARCHAR(150) NOT NULL,
    ano INTEGER NOT NULL CHECK (ano > 0),
    disponivel BOOLEAN NOT NULL DEFAULT 1
        CHECK (disponivel IN (0, 1)),
    categoria_id INTEGER NOT NULL,
    data_cadastro VARCHAR(30) NOT NULL,
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
);

CREATE TABLE emprestimos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    livro_id INTEGER NOT NULL,
    data_emprestimo VARCHAR(30) NOT NULL,
    data_prevista_devolucao VARCHAR(30) NOT NULL,
    data_devolucao VARCHAR(30),
    ativo BOOLEAN NOT NULL DEFAULT 1
        CHECK (ativo IN (0, 1)),
    status VARCHAR(20) NOT NULL DEFAULT 'ATIVO'
        CHECK (status IN ('ATIVO', 'DEVOLVIDO', 'ATRASADO')),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (livro_id) REFERENCES livros(id)
);

-- Indices para otimizacao de consultas e relatorios
CREATE INDEX idx_livros_categoria ON livros(categoria_id);
CREATE INDEX idx_emprestimos_usuario ON emprestimos(usuario_id);
CREATE INDEX idx_emprestimos_livro ON emprestimos(livro_id);
CREATE INDEX idx_emprestimos_status ON emprestimos(status);
CREATE INDEX idx_emprestimos_data ON emprestimos(data_emprestimo);

-- ----------------------------------------------------------------------------
-- 2. INSERCAO DE CATEGORIAS (10 REGISTROS)
-- ----------------------------------------------------------------------------

INSERT INTO categorias (id, nome, descricao) VALUES
(1, 'Engenharia de Software', 'Arquitetura de sistemas, padroes de projeto, testes e metodologias ageis.'),
(2, 'Banco de Dados', 'Modelagem relacional, SQL, administracao de SGBDs e bancos NoSQL.'),
(3, 'Algoritmos e Programacao', 'Logica de programacao, estruturas de dados e linguagens modernas.'),
(4, 'Inteligencia Artificial', 'Aprendizado de maquina, ciencia de dados e redes neurais.'),
(5, 'Redes e Seguranca', 'Infraestrutura de redes, protocolos, criptografia e seguranca da informacao.'),
(6, 'Matematica e Estatistica', 'Calculo, algebra linear, probabilidade e inferencia estatistica.'),
(7, 'Administracao e Gestao', 'Gestao de projetos, lideranca, empreendedorismo e processos.'),
(8, 'Literatura Brasileira', 'Classicos e obras contemporaneas da literatura nacional.'),
(9, 'Literatura Estrangeira', 'Romances, contos e obras classicas da literatura mundial.'),
(10, 'Historia e Filosofia', 'Historia geral, filosofia da ciencia, etica e pensamento critico.');

-- ----------------------------------------------------------------------------
-- 3. INSERCAO DE USUARIOS (10 INICIAIS PRESERVADOS + 340 GERADOS = 350 REGISTROS)
-- ----------------------------------------------------------------------------

INSERT INTO usuarios (id, nome, matricula, tipo_usuario, ativo, data_cadastro) VALUES
(1, 'Ana Clara Souza', 'MAT20250001', 'ALUNO', 1, '2025-01-10 08:30:00'),
(2, 'Bruno Henrique Lima', 'MAT20250002', 'ALUNO', 1, '2025-01-10 09:15:00'),
(3, 'Carlos Eduardo Mendes', 'MAT20250003', 'PROFESSOR', 1, '2025-01-11 10:00:00'),
(4, 'Daniela Ferreira Rocha', 'MAT20250004', 'ALUNO', 1, '2025-01-12 14:20:00'),
(5, 'Eduardo Nascimento Silva', 'MAT20250005', 'FUNCIONARIO', 1, '2025-01-13 11:10:00'),
(6, 'Fernanda Oliveira Costa', 'MAT20250006', 'PROFESSOR', 1, '2025-01-14 16:45:00'),
(7, 'Gabriel Martins Alves', 'MAT20250007', 'ALUNO', 1, '2025-01-15 08:50:00'),
(8, 'Helena Santos Ribeiro', 'MAT20250008', 'ALUNO', 1, '2025-01-16 13:05:00'),
(9, 'Igor Pereira Carvalho', 'MAT20250009', 'ALUNO', 0, '2025-01-17 15:40:00'),
(10, 'Juliana Azevedo Gomes', 'MAT20250010', 'FUNCIONARIO', 1, '2025-01-18 09:25:00');

WITH RECURSIVE seq_usuarios(n) AS (
    SELECT 11
    UNION ALL
    SELECT n + 1 FROM seq_usuarios WHERE n < 350
)
INSERT INTO usuarios (id, nome, matricula, tipo_usuario, ativo, data_cadastro)
SELECT
    n,
    CASE (n % 20)
        WHEN 0 THEN 'Lucas'
        WHEN 1 THEN 'Mariana'
        WHEN 2 THEN 'Rafael'
        WHEN 3 THEN 'Beatriz'
        WHEN 4 THEN 'Pedro'
        WHEN 5 THEN 'Camila'
        WHEN 6 THEN 'Mateus'
        WHEN 7 THEN 'Larissa'
        WHEN 8 THEN 'Thiago'
        WHEN 9 THEN 'Amanda'
        WHEN 10 THEN 'Felipe'
        WHEN 11 THEN 'Natalia'
        WHEN 12 THEN 'Gustavo'
        WHEN 13 THEN 'Leticia'
        WHEN 14 THEN 'Rodrigo'
        WHEN 15 THEN 'Patricia'
        WHEN 16 THEN 'Vinicius'
        WHEN 17 THEN 'Renata'
        WHEN 18 THEN 'Leonardo'
        ELSE 'Bianca'
    END || ' ' ||
    CASE ((n / 20) % 17)
        WHEN 0 THEN 'Almeida'
        WHEN 1 THEN 'Barbosa'
        WHEN 2 THEN 'Cardoso'
        WHEN 3 THEN 'Dias'
        WHEN 4 THEN 'Esteves'
        WHEN 5 THEN 'Freitas'
        WHEN 6 THEN 'Gomes'
        WHEN 7 THEN 'Holanda'
        WHEN 8 THEN 'Lopes'
        WHEN 9 THEN 'Machado'
        WHEN 10 THEN 'Nogueira'
        WHEN 11 THEN 'Oliveira'
        WHEN 12 THEN 'Pinto'
        WHEN 13 THEN 'Queiroz'
        WHEN 14 THEN 'Ramos'
        WHEN 15 THEN 'Teixeira'
        ELSE 'Vieira'
    END,
    'MAT2025' || printf('%04d', n),
    CASE
        WHEN n % 10 = 0 THEN 'FUNCIONARIO'
        WHEN n % 4 = 0 THEN 'PROFESSOR'
        ELSE 'ALUNO'
    END,
    CASE WHEN n % 19 = 0 THEN 0 ELSE 1 END,
    datetime('2025-01-18 10:00:00', '+' || ((n - 10) * 14) || ' hours')
FROM seq_usuarios;

-- ----------------------------------------------------------------------------
-- 4. INSERCAO DE LIVROS (10 INICIAIS PRESERVADOS + 630 GERADOS = 640 REGISTROS)
-- ----------------------------------------------------------------------------

INSERT INTO livros (id, titulo, autor, ano, disponivel, categoria_id, data_cadastro) VALUES
(1, 'Codigo Limpo', 'Robert C. Martin', 2009, 1, 1, '2025-01-05 09:00:00'),
(2, 'Sistemas de Banco de Dados', 'Ramez Elmasri', 2019, 1, 2, '2025-01-05 09:05:00'),
(3, 'Introducao a Algoritmos', 'Thomas H. Cormen', 2012, 1, 3, '2025-01-05 09:10:00'),
(4, 'Inteligencia Artificial: Uma Abordagem Moderna', 'Stuart Russell', 2021, 1, 4, '2025-01-05 09:15:00'),
(5, 'Redes de Computadores', 'Andrew S. Tanenbaum', 2011, 1, 5, '2025-01-05 09:20:00'),
(6, 'Calculo Volume 1', 'James Stewart', 2016, 1, 6, '2025-01-05 09:25:00'),
(7, 'A Startup Enxuta', 'Eric Ries', 2012, 1, 7, '2025-01-05 09:30:00'),
(8, 'Dom Casmurro', 'Machado de Assis', 1899, 1, 8, '2025-01-05 09:35:00'),
(9, '1984', 'George Orwell', 1949, 1, 9, '2025-01-05 09:40:00'),
(10, 'O Mundo Assombrado pelos Demonios', 'Carl Sagan', 1995, 1, 10, '2025-01-05 09:45:00');

WITH RECURSIVE seq_livros(n) AS (
    SELECT 11
    UNION ALL
    SELECT n + 1 FROM seq_livros WHERE n < 640
)
INSERT INTO livros (id, titulo, autor, ano, disponivel, categoria_id, data_cadastro)
SELECT
    n,
    CASE (((n - 1) % 10) + 1)
        WHEN 1 THEN 'Arquitetura Limpa e Padroes - Edicao ' || n
        WHEN 2 THEN 'Modelagem e SQL Avancado - Volume ' || n
        WHEN 3 THEN 'Estruturas de Dados em Python - Guia ' || n
        WHEN 4 THEN 'Fundamentos de Machine Learning - Tomo ' || n
        WHEN 5 THEN 'Seguranca e Protocolos de Rede - Serie ' || n
        WHEN 6 THEN 'Estatistica Aplicada a Ciencia - Caderno ' || n
        WHEN 7 THEN 'Gestao Estrategica e Projetos - Manual ' || n
        WHEN 8 THEN 'Contos e Cronicas Brasileiras - Coletanea ' || n
        WHEN 9 THEN 'Classicos da Literatura Universal - Obra ' || n
        ELSE 'Historia do Pensamento Cientifico - Estudo ' || n
    END,
    CASE (n % 15)
        WHEN 0 THEN 'Martin Fowler'
        WHEN 1 THEN 'Silberschatz e Korth'
        WHEN 2 THEN 'Luciano Ramalho'
        WHEN 3 THEN 'Aurelien Geron'
        WHEN 4 THEN 'James Kurose'
        WHEN 5 THEN 'Elon Lages Lima'
        WHEN 6 THEN 'Peter Drucker'
        WHEN 7 THEN 'Clarice Lispector'
        WHEN 8 THEN 'Fiodor Dostoievski'
        WHEN 9 THEN 'Yuval Noah Harari'
        WHEN 10 THEN 'Ian Sommerville'
        WHEN 11 THEN 'C. J. Date'
        WHEN 12 THEN 'Donald Knuth'
        WHEN 13 THEN 'Andrew Ng'
        ELSE 'Graciliano Ramos'
    END,
    1995 + (n % 32),
    1,
    ((n - 1) % 10) + 1,
    datetime('2025-01-06 08:00:00', '+' || ((n - 10) * 6) || ' hours')
FROM seq_livros;

-- ----------------------------------------------------------------------------
-- 5. INSERCAO DE EMPRESTIMOS (2.200 REGISTROS HISTORICOS E ATIVOS)
--    - IDs 1 a 2120: emprestimos concluidos ('DEVOLVIDO'), no prazo e com atraso
--    - IDs 2121 a 2200: 80 emprestimos em aberto ('ATIVO' e 'ATRASADO'), cada um
--      vinculado a um livro distinto (IDs 1 a
