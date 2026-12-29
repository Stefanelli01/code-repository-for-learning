Cenário 
    O gerente comercial deseja criar um ranking dos produtos mais caros cadastrados. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● ID da Categoria. 
        ● Preço. 
    Mostre os 20 produtos com maiores preços. 

Código

    SELECT
        nome_produto,
        preco,
        id_categoria
    FROM produtos
    ORDER BY preco DESC
    LIMIT 20;

Resultado

    Smartphone Samsung S24,4500.00,11
    Notebook Dell Inspiron,3500.00,11
    Geladeira,3500.00,12
    Televisão LG 50 Polegadas,3200.00,11
    Notebook Lenovo,2800.00,11
    Smartphone Samsung A54,1800.00,11
    Produto Sem Venda 03,900.00,11
    Microondas,650.00,12
    Caixa de Som Philips,299.90,11
    Perfume Premium,299.90,9
    Liquidificador,250.00,12
    Fone Bluetooth,199.90,11
    Queijo Importado Premium,199.90,14
    Carne Premium Importada,199.90,3
    Vinho Importado,120.00,14
    Jogo de Facas,120.00,12
    Ração Gato 10kg,99.90,10
    Ração Cachorro 10kg,89.90,10
    Panela Tramontina,89.90,12
    Carne Bovina Picanha 1kg,79.90,3
