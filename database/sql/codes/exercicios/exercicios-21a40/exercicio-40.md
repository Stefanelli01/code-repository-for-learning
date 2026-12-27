Cenário
A diretoria quer analisar produtos de alto valor e baixo estoque para avaliar risco de reposição.

Objetivo
    Liste:
        ● Nome do produto.
        ● Preço.
        ● Estoque.
    Retorne produtos:
        ● Com preço maior que R$ 500.
        ● Com estoque menor que 50.

Código

    SELECT
        nome_produto,
        preco,
        preco
    FROM produtos
    WHERE preco > 500 and estoque < 50;

Resultado

    Smartphone Samsung A54,1800.00,1800.00
    Smartphone Samsung S24,4500.00,4500.00
    Televisão LG 50 Polegadas,3200.00,3200.00
    Notebook Dell Inspiron,3500.00,3500.00
    Notebook Lenovo,2800.00,2800.00
    Microondas,650.00,650.00
    Geladeira,3500.00,3500.00
    Produto Sem Venda 03,900.00,900.00
