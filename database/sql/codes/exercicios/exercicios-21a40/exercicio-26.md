Cenário
O gerente de estoque deseja identificar todos os produtos que possuem pouco estoque para acompanhar possíveis reposições.

Objetivo
    Liste:
        ● Nome do produto.
        ● Estoque.
    Retorne apenas produtos com estoque menor que 50 unidades.

Código

    SELECT
        nome_produto,
        estoque
    FROM produtos
    WHERE estoque < 50;

Resultado

    Carne Premium Importada,20
    Torta Doce,40
    Perfume Premium,20
    Smartphone Samsung A54,40
    Smartphone Samsung S24,20
    Televisão LG 50 Polegadas,30
    Notebook Dell Inspiron,25
    Notebook Lenovo,30
    Jogo de Facas,40
    Liquidificador,35
    Microondas,30
    Geladeira,15
    Chocolate Importado,30
    Vinho Importado,25
    Queijo Importado Premium,15
    Produto Sem Venda 01,10
    Produto Sem Venda 02,5
    Produto Sem Venda 03,2
    Produto Estoque Zero,0
