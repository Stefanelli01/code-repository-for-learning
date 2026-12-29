Cenário 
    O setor comercial quer identificar produtos de categorias específicas para uma campanha. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Preço. 
        ● Estoque. 
    Retorne produtos das categorias: 
        ● Eletrônicos. 
        ● Utilidades Domésticas. 
        ● Higiene Pessoal. 

Código

    SELECT
        nome_produto,
        preco,
        estoque,
        id_categoria
    FROM produtos
    WHERE id_categoria IN (11, 12, 9)

Resultado

    Shampoo,18.90,150,9
    Condicionador,19.90,130,9
    Sabonete,3.50,400,9
    Creme Dental,7.90,250,9
    Escova Dental,9.90,180,9
    Desodorante,12.90,200,9
    Perfume Premium,299.90,20,9
    Smartphone Samsung A54,1800.00,40,11
    Smartphone Samsung S24,4500.00,20,11
    Televisão LG 50 Polegadas,3200.00,30,11
    Notebook Dell Inspiron,3500.00,25,11
    Notebook Lenovo,2800.00,30,11
    Fone Bluetooth,199.90,100,11
    Caixa de Som Philips,299.90,60,11
    Panela Tramontina,89.90,70,12
    Jogo de Facas,120.00,40,12
    Liquidificador,250.00,35,12
    Microondas,650.00,30,12
    Geladeira,3500.00,15,12
    Produto Sem Venda 03,900.00,2,11
