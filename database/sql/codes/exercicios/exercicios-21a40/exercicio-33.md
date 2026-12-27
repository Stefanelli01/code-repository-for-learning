Cenário
    O gerente de compras quer encontrar produtos de uma faixa específica de preço.

Objetivo
    Liste:
        ● Nome do produto.
        ● Preço.
    Retorne produtos com preço entre R$ 10 e R$ 20.

Código

    SELECT
        nome_produto,
        preco
    FROM produtos
    WHERE preco > 10 AND preco < 20;

Resultado

    Coca Cola 3 Litros,14.99
    Suco de Laranja Integral,12.90
    Suco de Uva Integral,15.90
    Café Tradicional 500g,18.90
    Chocolate em Pó,12.50
    Frango Inteiro 1kg,14.90
    Peito de Frango 1kg,19.90
    Hambúrguer Congelado,15.90
    Presunto 500g,18.90
    Mortadela 500g,12.90
    Morango Bandeja,12.90
    Uva Premium,19.90
    Bolo Chocolate,15.90
    Bolo Baunilha,14.90
    Pizza Congelada,18.90
    Lasanha Congelada,16.90
    Batata Frita Congelada,12.90
    Nuggets Frango,14.90
    Sorvete Chocolate,19.90
    Sorvete Morango,18.90
    Sabão em Pó 1kg,12.90
    Shampoo,18.90
    Condicionador,19.90
    Desodorante,12.90
    Petisco Cachorro,15.90
    Lenço Umedecido,12.90
