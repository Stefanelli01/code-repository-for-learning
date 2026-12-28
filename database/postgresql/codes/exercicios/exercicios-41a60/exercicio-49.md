Cenário 
    O setor de estoque precisa identificar produtos com quantidade crítica. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Estoque. 
    Retorne produtos com estoque menor ou igual a 20. 

Código

    SELECT
        nome_produto,
        estoque
    FROM produtos
    WHERE estoque <= 20;

Resultado

    Carne Premium Importada,20
    Perfume Premium,20
    Smartphone Samsung S24,20
    Geladeira,15
    Queijo Importado Premium,15
    Produto Sem Venda 01,10
    Produto Sem Venda 02,5
    Produto Sem Venda 03,2
    Produto Estoque Zero,0
