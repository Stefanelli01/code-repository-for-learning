Cenário 
    O gerente de vendas deseja analisar clientes que realizaram cadastro no segundo semestre de 2025. 

Objetivo 
    Liste: 
        ● Nome do cliente. 
        ● Data de cadastro. 
    Retorne apenas clientes cadastrados entre julho e dezembro de 2025. 

Código

    SELECT
        nome_cliente,
        data_cadastro
    FROM clientes
    WHERE data_cadastro > '2025-07-01' AND data_cadastro < '2025-12-31';

Resultado

    André Ferreira,2025-07-05
    Bianca Moreira,2025-07-10
    Diego Martins,2025-07-15
    Camila Fernandes,2025-07-20
    Vinicius Souza,2025-08-01
    Aline Ribeiro,2025-08-05
    Leonardo Alves,2025-08-10
    Natália Costa,2025-08-15
    Caio Mendes,2025-08-20
    Priscila Rocha,2025-09-01
    João Pedro Lima,2025-09-05
    Sabrina Martins,2025-09-10
    Murilo Santos,2025-09-15
    Helena Oliveira,2025-09-20
    Alexandre Souza,2025-10-01
    Melissa Carvalho,2025-10-05
    Vitor Fernandes,2025-10-10
    Clara Mendes,2025-10-15
    Samuel Rocha,2025-10-20
    Laura Martins,2025-11-01
