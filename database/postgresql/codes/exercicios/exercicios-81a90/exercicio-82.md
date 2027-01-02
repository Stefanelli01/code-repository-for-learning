Cenário 
    O setor de compras deseja analisar os produtos com maior valor de venda. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● ID da Marca. 
        ● Preço. 
    Mostre os produtos mais caros primeiro. 

Código

    SELECT DISTINCT
        nome_produto,
        id_marca,
        preco
    FROM produtos
    ORDER BY preco DESC;

Resultado

    Smartphone Samsung S24,17,4500.00
    Geladeira,35,3500.00
    Notebook Dell Inspiron,36,3500.00
    Televisão LG 50 Polegadas,18,3200.00
    Notebook Lenovo,38,2800.00
    Smartphone Samsung A54,17,1800.00
    Produto Sem Venda 03,40,900.00
    Microondas,33,650.00
    Caixa de Som Philips,20,299.90
    Perfume Premium,39,299.90
    Liquidificador,20,250.00
    Carne Premium Importada,39,199.90
    Fone Bluetooth,20,199.90
    Queijo Importado Premium,39,199.90
    Jogo de Facas,19,120.00
    Vinho Importado,39,120.00
    Ração Gato 10kg,15,99.90
    Panela Tramontina,19,89.90
    Ração Cachorro 10kg,15,89.90
    Carne Bovina Picanha 1kg,8,79.90
    Produto Sem Venda 02,40,75.00
    Produto Sem Venda 01,40,50.00
    Carne Bovina Alcatra 1kg,8,49.90
    Chocolate Importado,39,49.90
    Fralda Infantil G,10,45.90
    Fralda Infantil M,10,42.90
    Costela Bovina 1kg,8,39.90
    Fralda Infantil P,10,39.90
    Areia Sanitária Gato,16,29.90
    Carne Moída 1kg,8,29.90
    Torta Doce,22,29.90
    Arroz Branco 5kg,4,28.90
    Linguiça Toscana 1kg,7,25.90
    Queijo Prato 500g,6,24.90
    Filé de Frango,6,22.90
    Queijo Mussarela 500g,6,22.90
    Produto Estoque Zero,40,20.00
    Condicionador,14,19.90
    Peito de Frango 1kg,6,19.90
    Sorvete Chocolate,25,19.90
    Uva Premium,39,19.90
    Café Tradicional 500g,4,18.90
    Pizza Congelada,7,18.90
    Presunto 500g,7,18.90
    Shampoo,14,18.90
    Sorvete Morango,25,18.90
    Lasanha Congelada,7,16.90
    Bolo Chocolate,22,15.90
    Hambúrguer Congelado,7,15.90
    Petisco Cachorro,16,15.90
    Suco de Uva Integral,25,15.90
    Coca Cola 3 Litros,1,14.99
    Bolo Baunilha,22,14.90
    Frango Inteiro 1kg,6,14.90
    Nuggets Frango,6,14.90
    Batata Frita Congelada,7,12.90
    Desodorante,14,12.90
    Lenço Umedecido,10,12.90
    Morango Bandeja,40,12.90
    Mortadela 500g,9,12.90
    Sabão em Pó 1kg,12,12.90
    Suco de Laranja Integral,25,12.90
    Chocolate em Pó,4,12.50
    Coca Cola 2 Litros,1,9.99
    Escova Dental,13,9.90
    Limpador Multiuso,10,9.90
    Manteiga 200g,26,9.90
    Red Bull Energy Drink,29,9.90
    Maçã Fuji kg,40,8.99
    Pepsi 2 Litros,2,8.99
    Amaciante Roupa,10,8.90
    Arroz Integral 1kg,4,8.90
    Ketchup Tradicional,27,8.90
    Monster Energy 473ml,30,8.90
    Pão Integral,23,8.90
    Requeijão 200g,25,8.90
    Guaraná Antarctica 2 Litros,3,8.50
    Tomate kg,40,7.99
    Achocolatado 400g,4,7.90
    Creme Dental,13,7.90
    Desinfetante,10,7.90
    Feijão Carioca 1kg,4,7.90
    Pão de Forma,22,7.90
    Biscoito Integral,24,6.90
    Croissant,23,6.90
    Banana Prata kg,40,5.99
    Água Sanitária,11,5.90
    Chá Gelado Limão,3,5.90
    Farinha de Trigo 1kg,23,5.90
    Salgado Assado,23,5.90
    Iogurte Morango,25,5.50
    Batata kg,40,5.49
    Leite Desnatado 1L,26,5.40
    Açúcar Refinado 1kg,11,5.20
    Leite Integral 1L,26,5.20
    Laranja kg,40,4.99
    Iogurte Natural,25,4.90
    Milho Verde Lata,27,4.90
    Macarrão Parafuso 500g,24,4.80
    Coca Cola 350ml,1,4.50
    Macarrão Espaguete 500g,24,4.50
    Guaraná Antarctica 350ml,3,4.20
    Pepsi 350ml,2,4.00
    Cenoura kg,40,3.99
    "Água Mineral 1,5 Litros",4,3.50
    Biscoito Recheado,24,3.50
    Melancia kg,40,3.50
    Sabonete,13,3.50
    Alface Unidade,40,2.99
    Detergente Ypê,11,2.99
    Sal Refinado 1kg,11,2.80
    Coca Cola 200ml,1,2.50
    Esponja Limpeza,11,2.50
    Água Mineral 500ml,4,2.00
    Pão Francês Unidade,22,0.90
