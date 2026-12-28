Cenário
    A área comercial deseja encontrar clientes cadastrados durante o primeiro trimestre de 2025.

Objetivo
    Liste:
        ● Nome do cliente.
        ● Data de cadastro.
    Retorne clientes cadastrados entre janeiro e março de 2025.

Código

    SELECT
        nome_cliente,
        data_cadastro
    FROM clientes
    WHERE data_cadastro > '2025-01-01' AND data_cadastro < '2025-03-31'

Resultado

    João Silva,2025-01-05
    Maria Oliveira,2025-01-10
    Carlos Santos,2025-01-15
    Ana Souza,2025-01-20
    Pedro Costa,2025-02-01
    Juliana Alves,2025-02-05
    Fernanda Lima,2025-02-10
    Ricardo Mendes,2025-02-15
    Lucas Martins,2025-02-20
    Camila Rocha,2025-03-01
    Marcos Pereira,2025-03-05
    Patricia Almeida,2025-03-10
    Rafael Gomes,2025-03-15
    Amanda Ribeiro,2025-03-20
    Cliente VIP 02,2025-01-02
    Cliente VIP 03,2025-01-03
    Cliente VIP 04,2025-01-04
    Cliente VIP 05,2025-01-05
    Cliente VIP 06,2025-01-06
    Cliente VIP 07,2025-01-07
    Cliente VIP 08,2025-01-08
    Cliente VIP 09,2025-01-09
    Cliente VIP 10,2025-01-10
    Cliente VIP 11,2025-02-01
    Cliente VIP 12,2025-02-02
    Cliente VIP 13,2025-02-03
    Cliente VIP 14,2025-02-04
    Cliente VIP 15,2025-02-05
    Cliente VIP 16,2025-02-06
    Cliente VIP 17,2025-02-07
    Cliente VIP 18,2025-02-08
    Cliente VIP 19,2025-02-09
    Cliente VIP 20,2025-02-10
    Cliente Ocasião 01,2025-03-01
    Cliente Ocasião 02,2025-03-02
    Cliente Ocasião 03,2025-03-03
    Cliente Ocasião 04,2025-03-04
    Cliente Ocasião 05,2025-03-05
    Cliente Ocasião 06,2025-03-06
    Cliente Ocasião 07,2025-03-07
    Cliente Ocasião 08,2025-03-08
    Cliente Ocasião 09,2025-03-09
    Cliente Ocasião 10,2025-03-10
