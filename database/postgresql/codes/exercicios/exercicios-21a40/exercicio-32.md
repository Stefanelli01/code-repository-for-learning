Cenário
    O setor de estoque quer localizar produtos que estão sem quantidade disponível.

Objetivo
    Liste:
        ● Nome do produto.
        ● Estoque.
    Retorne somente produtos com estoque igual a zero.

Código

    SELECT
        nome_produto,
        estoque
    FROM produtos
    WHERE estoque = 0;

Resultado

    Produto Estoque Zero,0
