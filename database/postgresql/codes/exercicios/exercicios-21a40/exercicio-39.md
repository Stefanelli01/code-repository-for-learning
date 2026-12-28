Cenário
    O setor de estoque quer identificar produtos que possuem grande quantidade armazenada.

Objetivo
    Liste:
        ● Nome do produto.
        ● Estoque.
    Retorne produtos com estoque maior ou igual a 300 unidades.

Código

    SELECT
        nome_produto,
        estoque
    FROM produtos
    WHERE estoque >= 300;

Resultado

    Coca Cola 200ml,300
    Água Mineral 500ml,400
    "Água Mineral 1,5 Litros",300
    Macarrão Espaguete 500g,300
    Sal Refinado 1kg,350
    Biscoito Recheado,300
    Pão Francês Unidade,800
    Detergente Ypê,500
    Sabão em Pó 1kg,300
    Água Sanitária,350
    Esponja Limpeza,400
    Sabonete,400
