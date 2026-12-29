Cenário 
    O gerente de produtos deseja encontrar produtos premium para uma análise estratégica. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Preço. 
        ● Estoque. 
    Retorne produtos: 
        ● Com preço acima de R$ 1.000. 
        ● Que possuem estoque disponível. 

Código

    SELECT
        nome_produto,
        preco,
        estoque
    FROM produtos
    WHERE estoque > 0 AND preco > 1000;

Resultado

    Smartphone Samsung A54,1800.00,40
    Smartphone Samsung S24,4500.00,20
    Televisão LG 50 Polegadas,3200.00,30
    Notebook Dell Inspiron,3500.00,25
    Notebook Lenovo,2800.00,30
    Geladeira,3500.00,15
