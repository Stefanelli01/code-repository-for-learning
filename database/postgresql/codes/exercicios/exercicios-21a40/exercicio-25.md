Cenário
    A diretoria quer uma visão geral do cadastro de produtos antes de iniciar análises mais avançadas.

Objetivo
    Liste:
        ● Nome do produto.
        ● Preço.
        ● Estoque.
    Renomeie:
        ● Nome do produto → Produto.
        ● Estoque → Quantidade Disponível.

Código

    SELECT
        nome_produto AS "Produto",
        preco,
        estoque AS "Quantidade Disponível"
    FROM produtos;

Resultado

    Coca Cola 200ml,2.50,300
    Coca Cola 350ml,4.50,250
    Coca Cola 2 Litros,9.99,180
    Coca Cola 3 Litros,14.99,120
    Pepsi 350ml,4.00,200
    Pepsi 2 Litros,8.99,150
    Guaraná Antarctica 350ml,4.20,220
    Guaraná Antarctica 2 Litros,8.50,170
    Red Bull Energy Drink,9.90,80
    Monster Energy 473ml,8.90,90
    Água Mineral 500ml,2.00,400
    "Água Mineral 1,5 Litros",3.50,300
    Suco de Laranja Integral,12.90,100
    Suco de Uva Integral,15.90,80
    Chá Gelado Limão,5.90,150
    Arroz Branco 5kg,28.90,250
    Arroz Integral 1kg,8.90,150
    Feijão Carioca 1kg,7.90,200
    Macarrão Espaguete 500g,4.50,300
    Macarrão Parafuso 500g,4.80,280
    Açúcar Refinado 1kg,5.20,220
    Sal Refinado 1kg,2.80,350
    Farinha de Trigo 1kg,5.90,180
    Café Tradicional 500g,18.90,170
    Chocolate em Pó,12.50,120
    Achocolatado 400g,7.90,140
    Biscoito Recheado,3.50,300
    Biscoito Integral,6.90,100
    Milho Verde Lata,4.90,130
    Ketchup Tradicional,8.90,90
    Carne Bovina Picanha 1kg,79.90,60
    Carne Bovina Alcatra 1kg,49.90,80
    Carne Moída 1kg,29.90,100
    Frango Inteiro 1kg,14.90,150
    Peito de Frango 1kg,19.90,130
    Linguiça Toscana 1kg,25.90,90
    Costela Bovina 1kg,39.90,70
    Hambúrguer Congelado,15.90,120
    Filé de Frango,22.90,100
    Carne Premium Importada,199.90,20
    Queijo Mussarela 500g,22.90,100
    Presunto 500g,18.90,120
    Mortadela 500g,12.90,140
    Queijo Prato 500g,24.90,90
    Requeijão 200g,8.90,160
    Iogurte Natural,4.90,200
    Iogurte Morango,5.50,180
    Leite Integral 1L,5.20,250
    Leite Desnatado 1L,5.40,180
    Manteiga 200g,9.90,120
    Banana Prata kg,5.99,200
    Maçã Fuji kg,8.99,150
    Laranja kg,4.99,180
    Tomate kg,7.99,160
    Batata kg,5.49,200
    Cenoura kg,3.99,170
    Alface Unidade,2.99,100
    Melancia kg,3.50,120
    Morango Bandeja,12.90,70
    Uva Premium,19.90,50
    Pão Francês Unidade,0.90,800
    Pão de Forma,7.90,150
    Bolo Chocolate,15.90,80
    Bolo Baunilha,14.90,70
    Croissant,6.90,100
    Pão Integral,8.90,120
    Torta Doce,29.90,40
    Salgado Assado,5.90,150
    Pizza Congelada,18.90,100
    Lasanha Congelada,16.90,120
    Batata Frita Congelada,12.90,150
    Nuggets Frango,14.90,130
    Sorvete Chocolate,19.90,90
    Sorvete Morango,18.90,80
    Detergente Ypê,2.99,500
    Sabão em Pó 1kg,12.90,300
    Amaciante Roupa,8.90,250
    Água Sanitária,5.90,350
    Desinfetante,7.90,280
    Esponja Limpeza,2.50,400
    Limpador Multiuso,9.90,200
    Shampoo,18.90,150
    Condicionador,19.90,130
    Sabonete,3.50,400
    Creme Dental,7.90,250
    Escova Dental,9.90,180
    Desodorante,12.90,200
    Perfume Premium,299.90,20
    Ração Cachorro 10kg,89.90,100
    Ração Gato 10kg,99.90,80
    Petisco Cachorro,15.90,120
    Areia Sanitária Gato,29.90,90
    Smartphone Samsung A54,1800.00,40
    Smartphone Samsung S24,4500.00,20
    Televisão LG 50 Polegadas,3200.00,30
    Notebook Dell Inspiron,3500.00,25
    Notebook Lenovo,2800.00,30
    Fone Bluetooth,199.90,100
    Caixa de Som Philips,299.90,60
    Panela Tramontina,89.90,70
    Jogo de Facas,120.00,40
    Liquidificador,250.00,35
    Microondas,650.00,30
    Geladeira,3500.00,15
    Fralda Infantil P,39.90,100
    Fralda Infantil M,42.90,120
    Fralda Infantil G,45.90,90
    Lenço Umedecido,12.90,150
    Chocolate Importado,49.90,30
    Vinho Importado,120.00,25
    Queijo Importado Premium,199.90,15
    Produto Sem Venda 01,50.00,10
    Produto Sem Venda 02,75.00,5
    Produto Sem Venda 03,900.00,2
    Produto Estoque Zero,20.00,0
