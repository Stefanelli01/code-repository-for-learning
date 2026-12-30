Cenário 
    A gerência deseja analisar os produtos mais baratos disponíveis no supermercado. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Preço. 
    Mostre os 15 menores preços. 

Código

    SELECT DISTINCT
        nome_produto,
        preco
    FROM produtos
    ORDER BY preco ASC
    LIMIT 15;

Resultado

    Pão Francês Unidade,0.90
    Água Mineral 500ml,2.00
    Coca Cola 200ml,2.50
    Esponja Limpeza,2.50
    Sal Refinado 1kg,2.80
    Alface Unidade,2.99
    Detergente Ypê,2.99
    "Água Mineral 1,5 Litros",3.50
    Biscoito Recheado,3.50
    Melancia kg,3.50
    Sabonete,3.50
    Cenoura kg,3.99
    Pepsi 350ml,4.00
    Guaraná Antarctica 350ml,4.20
    Coca Cola 350ml,4.50
