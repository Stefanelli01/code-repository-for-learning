Cenário 
    O estoque precisa gerar uma lista dos produtos com maior quantidade armazenada. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Estoque. 
    Mostre os 10 produtos com maior estoque. 

Código

    SELECT DISTINCT
        nome_produto,
        estoque
    FROM produtos
    ORDER BY estoque DESC 
    LIMIT 10;

Resultado

    Pão Francês Unidade,800
    Detergente Ypê,500
    Água Mineral 500ml,400
    Esponja Limpeza,400
    Sabonete,400
    Água Sanitária,350
    Sal Refinado 1kg,350
    "Água Mineral 1,5 Litros",300
    Biscoito Recheado,300
    Coca Cola 200ml,300
