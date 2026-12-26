Cenário
    O gerente de estoque quer visualizar o cadastro completo dos produtos para conferência.

Objetivo
    Liste:
        ● Nome do produto.
        ● Código da categoria.
        ● Código da marca.
        ● Preço.
        ● Estoque.

Código

    SELECT
        nome_produto,
        id_categoria,
        id_marca,
        preco,
        estoque
    FROM produtos;

Resultado

    Coca Cola 200ml,1,1,2.50,300
    Coca Cola 350ml,1,1,4.50,250
    Coca Cola 2 Litros,1,1,9.99,180
    Coca Cola 3 Litros,1,1,14.99,120
    Pepsi 350ml,1,2,4.00,200
    Pepsi 2 Litros,1,2,8.99,150
    Guaraná Antarctica 350ml,1,3,4.20,220
    Guaraná Antarctica 2 Litros,1,3,8.50,170
    Red Bull Energy Drink,1,29,9.90,80
    Monster Energy 473ml,1,30,8.90,90
    Água Mineral 500ml,1,4,2.00,400
    "Água Mineral 1,5 Litros",1,4,3.50,300
    Suco de Laranja Integral,1,25,12.90,100
    Suco de Uva Integral,1,25,15.90,80
    Chá Gelado Limão,1,3,5.90,150
    Arroz Branco 5kg,2,4,28.90,250
    Arroz Integral 1kg,2,4,8.90,150
    Feijão Carioca 1kg,2,4,7.90,200
    Macarrão Espaguete 500g,2,24,4.50,300
    Macarrão Parafuso 500g,2,24,4.80,280
    Açúcar Refinado 1kg,2,11,5.20,220
    Sal Refinado 1kg,2,11,2.80,350
    Farinha de Trigo 1kg,2,23,5.90,180
    Café Tradicional 500g,2,4,18.90,170
    Chocolate em Pó,2,4,12.50,120
    Achocolatado 400g,2,4,7.90,140
    Biscoito Recheado,2,24,3.50,300
    Biscoito Integral,2,24,6.90,100
    Milho Verde Lata,2,27,4.90,130
    Ketchup Tradicional,2,27,8.90,90
    Carne Bovina Picanha 1kg,3,8,79.90,60
    Carne Bovina Alcatra 1kg,3,8,49.90,80
    Carne Moída 1kg,3,8,29.90,100
    Frango Inteiro 1kg,3,6,14.90,150
    Peito de Frango 1kg,3,6,19.90,130
    Linguiça Toscana 1kg,3,7,25.90,90
    Costela Bovina 1kg,3,8,39.90,70
    Hambúrguer Congelado,3,7,15.90,120
    Filé de Frango,3,6,22.90,100
    Carne Premium Importada,3,39,199.90,20
    Queijo Mussarela 500g,4,6,22.90,100
    Presunto 500g,4,7,18.90,120
    Mortadela 500g,4,9,12.90,140
    Queijo Prato 500g,4,6,24.90,90
    Requeijão 200g,4,25,8.90,160
    Iogurte Natural,4,25,4.90,200
    Iogurte Morango,4,25,5.50,180
    Leite Integral 1L,4,26,5.20,250
    Leite Desnatado 1L,4,26,5.40,180
    Manteiga 200g,4,26,9.90,120
    Banana Prata kg,5,40,5.99,200
    Maçã Fuji kg,5,40,8.99,150
    Laranja kg,5,40,4.99,180
    Tomate kg,5,40,7.99,160
    Batata kg,5,40,5.49,200
    Cenoura kg,5,40,3.99,170
    Alface Unidade,5,40,2.99,100
    Melancia kg,5,40,3.50,120
    Morango Bandeja,5,40,12.90,70
    Uva Premium,5,39,19.90,50
    Pão Francês Unidade,6,22,0.90,800
    Pão de Forma,6,22,7.90,150
    Bolo Chocolate,6,22,15.90,80
    Bolo Baunilha,6,22,14.90,70
    Croissant,6,23,6.90,100
    Pão Integral,6,23,8.90,120
    Torta Doce,6,22,29.90,40
    Salgado Assado,6,23,5.90,150
    Pizza Congelada,7,7,18.90,100
    Lasanha Congelada,7,7,16.90,120
    Batata Frita Congelada,7,7,12.90,150
    Nuggets Frango,7,6,14.90,130
    Sorvete Chocolate,7,25,19.90,90
    Sorvete Morango,7,25,18.90,80
    Detergente Ypê,8,11,2.99,500
    Sabão em Pó 1kg,8,12,12.90,300
    Amaciante Roupa,8,10,8.90,250
    Água Sanitária,8,11,5.90,350
    Desinfetante,8,10,7.90,280
    Esponja Limpeza,8,11,2.50,400
    Limpador Multiuso,8,10,9.90,200
    Shampoo,9,14,18.90,150
    Condicionador,9,14,19.90,130
    Sabonete,9,13,3.50,400
    Creme Dental,9,13,7.90,250
    Escova Dental,9,13,9.90,180
    Desodorante,9,14,12.90,200
    Perfume Premium,9,39,299.90,20
    Ração Cachorro 10kg,10,15,89.90,100
    Ração Gato 10kg,10,15,99.90,80
    Petisco Cachorro,10,16,15.90,120
    Areia Sanitária Gato,10,16,29.90,90
    Smartphone Samsung A54,11,17,1800.00,40
    Smartphone Samsung S24,11,17,4500.00,20
    Televisão LG 50 Polegadas,11,18,3200.00,30
    Notebook Dell Inspiron,11,36,3500.00,25
    Notebook Lenovo,11,38,2800.00,30
    Fone Bluetooth,11,20,199.90,100
    Caixa de Som Philips,11,20,299.90,60
    Panela Tramontina,12,19,89.90,70
    Jogo de Facas,12,19,120.00,40
    Liquidificador,12,20,250.00,35
    Microondas,12,33,650.00,30
    Geladeira,12,35,3500.00,15
    Fralda Infantil P,13,10,39.90,100
    Fralda Infantil M,13,10,42.90,120
    Fralda Infantil G,13,10,45.90,90
    Lenço Umedecido,13,10,12.90,150
    Chocolate Importado,14,39,49.90,30
    Vinho Importado,14,39,120.00,25
    Queijo Importado Premium,14,39,199.90,15
    Produto Sem Venda 01,2,40,50.00,10
    Produto Sem Venda 02,8,40,75.00,5
    Produto Sem Venda 03,11,40,900.00,2
    Produto Estoque Zero,2,40,20.00,0
