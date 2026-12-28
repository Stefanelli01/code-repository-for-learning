Cenário 
    O gerente de produtos deseja localizar produtos cujo nome possui a palavra "Samsung". 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Preço. 

Código

    SELECT
        nome_produto,
        preco
    FROM produtos
    WHERE nome_produto ILIKE '%Samsung%';

Resultado

    Smartphone Samsung A54,1800.00
    Smartphone Samsung S24,4500.00
