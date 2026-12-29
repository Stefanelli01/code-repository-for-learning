 Cenário 
    O gerente deseja encontrar funcionários contratados antes de julho de 2025. 

Objetivo 
    Liste: 
        ● Nome do funcionário. 
        ● Data de admissão. 

Código

    SELECT
        nome_funcionario,
        data_admissao
    FROM funcionarios
    WHERE data_admissao < '2025-07-01'

Resultado

    Carlos Eduardo Almeida,2025-01-10
    Fernanda Oliveira Souza,2025-01-15
    Ricardo Martins Costa,2025-02-05
    Juliana Ferreira Lima,2025-02-20
    Marcos Antônio Silva,2025-03-01
    João Pedro Santos,2025-03-10
    Maria Clara Oliveira,2025-03-15
    Lucas Henrique Alves,2025-03-20
    Ana Beatriz Costa,2025-04-01
    Pedro Henrique Souza,2025-04-10
    Camila Rodrigues Lima,2025-04-15
    Rafael Mendes Silva,2025-04-20
    Larissa Martins Rocha,2025-05-05
    Gustavo Oliveira Santos,2025-05-15
    Amanda Carvalho Lima,2025-05-20
    Bruno Ferreira Santos,2025-06-01
    Patricia Alves Costa,2025-06-10
    Diego Martins Oliveira,2025-06-15
    Beatriz Souza Lima,2025-06-20
    Funcionário Sem Venda 01,2024-09-01
    Funcionário Sem Venda 04,2024-10-01
