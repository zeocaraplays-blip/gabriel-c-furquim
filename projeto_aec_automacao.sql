-- ======================================================
-- PROJETO: DASHBOARD DINÂMICO DE QUALIDADE (AeC)
-- AUTOR: GABRIEL FURQUIM
-- DESCRIÇÃO: Estruturação e povoamento de base de dados
-- ======================================================

-- 1. Criação da Tabela de Funcionários (Mestre)
CREATE TABLE IF NOT EXISTS funcionarios (
    id_func INT AUTO_INCREMENT PRIMARY KEY,
    nome_completo VARCHAR(100) NOT NULL
);

-- 2. Criação da Tabela de Registros de Atendimento (Notas)
CREATE TABLE IF NOT EXISTS registros_atendimento (
    id_registro INT AUTO_INCREMENT PRIMARY KEY,
    id_func INT,
    nota DECIMAL(5,2),
    data_registro DATE,
    FOREIGN KEY (id_func) REFERENCES funcionarios(id_func)
);

-- 3. Povoando com dados de exemplo
INSERT INTO funcionarios (nome_completo) VALUES 
('Atendente Alpha'), 
('Atendente Beta'), 
('Atendente Gamma');

-- Inserindo as notas (O banco gera o ID automaticamente)
INSERT INTO registros_atendimento (id_func, nota, data_registro) VALUES 
(1, 85.50, '2026-04-20'),
(2, 42.00, '2026-04-21'),
(3, 78.90, '2026-04-22');

-- 4. Query de Integração para o Excel (Power Query)
SELECT 
    f.nome_completo AS Atendente,
    r.nota AS Nota_Final,
    r.data_registro AS Data,
    70 AS Meta_Qualidade -- Linha de corte fixa para o gráfico
FROM registros_atendimento r
JOIN funcionarios f ON r.id_func = f.id_func;