Cenário 
    O setor financeiro deseja consultar vendas realizadas em determinados meses. 

Objetivo 
    Liste: 
        ● ID da venda. 
        ● Data da venda. 
        ● Valor total. 
    Retorne vendas realizadas em: 
        ● Janeiro. 
        ● Fevereiro. 
        ● Março de 2025. 

Código

    SELECT
        id_venda,
        data_venda,
        valor_total
    FROM vendas
    WHERE data_venda > '2025-01-01' AND data_venda < '2025-03-01'

Resultado

    1,2025-01-03,185.70
    2,2025-01-04,320.50
    3,2025-01-06,95.80
    4,2025-01-08,540.90
    5,2025-01-10,230.40
    6,2025-01-12,780.60
    7,2025-01-15,150.30
    8,2025-01-18,420.90
    9,2025-01-20,890.00
    10,2025-01-25,270.80
    11,2025-01-27,310.40
    12,2025-01-29,670.20
    13,2025-01-30,145.90
    14,2025-02-02,390.50
    15,2025-02-04,720.80
    16,2025-02-06,210.70
    17,2025-02-09,580.40
    18,2025-02-11,940.90
    19,2025-02-14,350.60
    20,2025-02-17,125.50
    21,2025-02-20,430.30
    22,2025-02-22,860.90
    23,2025-02-25,275.40
    24,2025-02-27,610.80
