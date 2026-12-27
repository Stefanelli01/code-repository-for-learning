Cenário
    O marketing quer encontrar produtos relacionados à marca Coca-Cola.

Objetivo
    Liste:
        ● Nome do produto.
        ● Marca.
    Retorne produtos cujo nome contenha "Coca".

Código

    SELECT
        nome_produto,
        id_marca
    FROM produtos
    WHERE nome_produto ILIKE '%Coca%';

Resultado

    Coca Cola 200ml,1
    Coca Cola 350ml,1
    Coca Cola 2 Litros,1
    Coca Cola 3 Litros,1
