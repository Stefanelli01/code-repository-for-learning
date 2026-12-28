Cenário
    O gerente de produtos deseja localizar todos os produtos que possuem a palavra "Chocolate" no nome.

Objetivo
    Liste:
        ● Nome do produto.
        ● Preço.
    Retorne apenas produtos com "Chocolate" no nome

Código

    SELECT
        nome_produto,
        preco
    FROM produtos
    WHERE nome_produto ILIKE '%Chocolate%';

Resultado

    Chocolate em Pó,12.50
    Bolo Chocolate,15.90
    Sorvete Chocolate,19.90
    Chocolate Importado,49.90
