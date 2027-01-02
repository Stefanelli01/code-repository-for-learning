Cenário 
    O RH deseja analisar os funcionários contratados mais recentemente. 

Objetivo 
    Liste: 
        ● Nome do funcionário. 
        ● Data de admissão. 
    Mostre primeiro os funcionários com datas de admissão mais recentes. 

Código

    SELECT DISTINCT
        nome_funcionario,
        data_admissao
    FROM funcionarios
    ORDER BY data_admissao ASC;

Resultado

    Funcionário Sem Venda 01,2024-09-01
    Funcionário Sem Venda 04,2024-10-01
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
    Felipe Rodrigues Silva,2025-07-01
    Roberto Almeida,2025-07-10
    Carolina Mendes,2025-07-15
    Thiago Fernandes,2025-08-01
    Isabela Rocha,2025-08-10
    Daniel Costa,2025-08-20
    Funcionário Sem Venda 02,2025-09-10
    Funcionário Sem Venda 03,2025-09-15
    Funcionário Sem Venda 05,2025-10-10
