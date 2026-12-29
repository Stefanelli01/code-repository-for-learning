Cenário 
    A diretoria quer identificar vendas consideradas pequenas para uma análise de comportamento. 

Objetivo 
    Liste: 
        ● ID da venda. 
        ● Valor total. 
    Retorne vendas abaixo de R$ 200. 

Código

    SELECT
        id_venda,
        valor_total
    FROM vendas
    WHERE valor_total < 200;

Resultado

    1,185.70
    3,95.80
    7,150.30
    13,145.90
    20,125.50
    25,190.20
    32,110.40
    38,180.90
