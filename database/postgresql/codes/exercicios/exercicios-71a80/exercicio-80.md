Cenário 
    A equipe de vendas deseja consultar os clientes cadastrados mais antigos. 

Objetivo 
    Liste: 
        ● Nome do cliente. 
        ● Data de cadastro. 
    Mostre primeiro os clientes cadastrados há mais tempo. 

Código

    SELECT DISTINCT
        nome_cliente,
        data_cadastro
    FROM clientes
    ORDER BY data_cadastro DESC;

Resultado

    Cliente Sem Compra 10,2026-01-10
    Cliente Sem Compra 09,2026-01-09
    Cliente Sem Compra 08,2026-01-08
    Cliente Sem Compra 07,2026-01-07
    Cliente Sem Compra 06,2026-01-06
    Cliente Sem Compra 05,2026-01-05
    Cliente Sem Compra 04,2026-01-04
    Cliente Sem Compra 03,2026-01-03
    Cliente Sem Compra 02,2026-01-02
    Cliente Sem Compra 01,2026-01-01
    Laura Martins,2025-11-01
    Samuel Rocha,2025-10-20
    Clara Mendes,2025-10-15
    Vitor Fernandes,2025-10-10
    Melissa Carvalho,2025-10-05
    Alexandre Souza,2025-10-01
    Helena Oliveira,2025-09-20
    Murilo Santos,2025-09-15
    Sabrina Martins,2025-09-10
    João Pedro Lima,2025-09-05
    Priscila Rocha,2025-09-01
    Caio Mendes,2025-08-20
    Natália Costa,2025-08-15
    Leonardo Alves,2025-08-10
    Aline Ribeiro,2025-08-05
    Vinicius Souza,2025-08-01
    Camila Fernandes,2025-07-20
    Diego Martins,2025-07-15
    Bianca Moreira,2025-07-10
    André Ferreira,2025-07-05
    Leticia Ramos,2025-07-01
    Henrique Castro,2025-06-20
    Renata Silva,2025-06-15
    Daniel Martins,2025-06-10
    Mariana Rocha,2025-06-05
    Gustavo Mendes,2025-06-01
    Isabela Costa,2025-05-20
    Eduardo Lima,2025-05-15
    Carolina Souza,2025-05-10
    Rodrigo Alves,2025-05-05
    Beatriz Oliveira,2025-05-01
    Thiago Santos,2025-04-20
    Gabriela Martins,2025-04-15
    Felipe Rodrigues,2025-04-10
    Larissa Fernandes,2025-04-05
    Bruno Carvalho,2025-04-01
    Amanda Ribeiro,2025-03-20
    Rafael Gomes,2025-03-15
    Cliente Ocasião 10,2025-03-10
    Patricia Almeida,2025-03-10
    Cliente Ocasião 09,2025-03-09
    Cliente Ocasião 08,2025-03-08
    Cliente Ocasião 07,2025-03-07
    Cliente Ocasião 06,2025-03-06
    Cliente Ocasião 05,2025-03-05
    Marcos Pereira,2025-03-05
    Cliente Ocasião 04,2025-03-04
    Cliente Ocasião 03,2025-03-03
    Cliente Ocasião 02,2025-03-02
    Camila Rocha,2025-03-01
    Cliente Ocasião 01,2025-03-01
    Lucas Martins,2025-02-20
    Ricardo Mendes,2025-02-15
    Cliente VIP 20,2025-02-10
    Fernanda Lima,2025-02-10
    Cliente VIP 19,2025-02-09
    Cliente VIP 18,2025-02-08
    Cliente VIP 17,2025-02-07
    Cliente VIP 16,2025-02-06
    Cliente VIP 15,2025-02-05
    Juliana Alves,2025-02-05
    Cliente VIP 14,2025-02-04
    Cliente VIP 13,2025-02-03
    Cliente VIP 12,2025-02-02
    Cliente VIP 11,2025-02-01
    Pedro Costa,2025-02-01
    Ana Souza,2025-01-20
    Carlos Santos,2025-01-15
    Cliente VIP 10,2025-01-10
    Maria Oliveira,2025-01-10
    Cliente VIP 09,2025-01-09
    Cliente VIP 08,2025-01-08
    Cliente VIP 07,2025-01-07
    Cliente VIP 06,2025-01-06
    Cliente VIP 05,2025-01-05
    João Silva,2025-01-05
    Cliente VIP 04,2025-01-04
    Cliente VIP 03,2025-01-03
    Cliente VIP 02,2025-01-02
    Cliente VIP 01,2025-01-01
