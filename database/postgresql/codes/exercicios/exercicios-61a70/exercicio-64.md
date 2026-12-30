Cenário 
    O diretor comercial deseja visualizar os clientes mais recentes cadastrados. 

Objetivo 
    Liste: 
        ● Nome do cliente. 
        ● Data de cadastro. 
    Mostre os clientes mais novos primeiro. 

Código

    SELECT 
        nome_cliente,
        data_cadastro
    FROM clientes
    ORDER BY data_cadastro ASC;

Resultado

    Cliente VIP 01,2025-01-01
    Cliente VIP 02,2025-01-02
    Cliente VIP 03,2025-01-03
    Cliente VIP 04,2025-01-04
    João Silva,2025-01-05
    Cliente VIP 05,2025-01-05
    Cliente VIP 06,2025-01-06
    Cliente VIP 07,2025-01-07
    Cliente VIP 08,2025-01-08
    Cliente VIP 09,2025-01-09
    Maria Oliveira,2025-01-10
    Cliente VIP 10,2025-01-10
    Carlos Santos,2025-01-15
    Ana Souza,2025-01-20
    Cliente VIP 11,2025-02-01
    Pedro Costa,2025-02-01
    Cliente VIP 12,2025-02-02
    Cliente VIP 13,2025-02-03
    Cliente VIP 14,2025-02-04
    Juliana Alves,2025-02-05
    Cliente VIP 15,2025-02-05
    Cliente VIP 16,2025-02-06
    Cliente VIP 17,2025-02-07
    Cliente VIP 18,2025-02-08
    Cliente VIP 19,2025-02-09
    Fernanda Lima,2025-02-10
    Cliente VIP 20,2025-02-10
    Ricardo Mendes,2025-02-15
    Lucas Martins,2025-02-20
    Camila Rocha,2025-03-01
    Cliente Ocasião 01,2025-03-01
    Cliente Ocasião 02,2025-03-02
    Cliente Ocasião 03,2025-03-03
    Cliente Ocasião 04,2025-03-04
    Cliente Ocasião 05,2025-03-05
    Marcos Pereira,2025-03-05
    Cliente Ocasião 06,2025-03-06
    Cliente Ocasião 07,2025-03-07
    Cliente Ocasião 08,2025-03-08
    Cliente Ocasião 09,2025-03-09
    Patricia Almeida,2025-03-10
    Cliente Ocasião 10,2025-03-10
    Rafael Gomes,2025-03-15
    Amanda Ribeiro,2025-03-20
    Bruno Carvalho,2025-04-01
    Larissa Fernandes,2025-04-05
    Felipe Rodrigues,2025-04-10
    Gabriela Martins,2025-04-15
    Thiago Santos,2025-04-20
    Beatriz Oliveira,2025-05-01
    Rodrigo Alves,2025-05-05
    Carolina Souza,2025-05-10
    Eduardo Lima,2025-05-15
    Isabela Costa,2025-05-20
    Gustavo Mendes,2025-06-01
    Mariana Rocha,2025-06-05
    Daniel Martins,2025-06-10
    Renata Silva,2025-06-15
    Henrique Castro,2025-06-20
    Leticia Ramos,2025-07-01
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
    Cliente Sem Compra 01,2026-01-01
    Cliente Sem Compra 02,2026-01-02
    Cliente Sem Compra 03,2026-01-03
    Cliente Sem Compra 04,2026-01-04
    Cliente Sem Compra 05,2026-01-05
    Cliente Sem Compra 06,2026-01-06
    Cliente Sem Compra 07,2026-01-07
    Cliente Sem Compra 08,2026-01-08
    Cliente Sem Compra 09,2026-01-09
    Cliente Sem Compra 10,2026-01-10
