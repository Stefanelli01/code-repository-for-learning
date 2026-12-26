Cenário
O gerente deseja encontrar produtos que possuem preço baixo para criar uma promoção.

Objetivo
    Liste:
        ● Nome do produto.
        ● Preço.
    Retorne produtos com preço menor que R$ 5.

Código

    SELECT
        nome_produto,
        preco
    FROM produtos
    WHERE preco < 5;

Resultado

    Coca Cola 200ml,2.50
    Coca Cola 350ml,4.50
    Pepsi 350ml,4.00
    Guaraná Antarctica 350ml,4.20
    Água Mineral 500ml,2.00
    "Água Mineral 1,5 Litros",3.50
    Macarrão Espaguete 500g,4.50
    Macarrão Parafuso 500g,4.80
    Sal Refinado 1kg,2.80
    Biscoito Recheado,3.50
    Milho Verde Lata,4.90
    Iogurte Natural,4.90
    Laranja kg,4.99
    Cenoura kg,3.99
    Alface Unidade,2.99
    Melancia kg,3.50
    Pão Francês Unidade,0.90
    Detergente Ypê,2.99
    Esponja Limpeza,2.50
    Sabonete,3.50
