Cenário
    O gerente da loja deseja conhecer todos os produtos cadastrados no sistema para iniciar uma análise do catálogo.
Objetivo
    Liste:
        ● Nome do produto.
        ● Preço.
        ● Estoque.

Código:
    
    SELECT *
    FROM produtos;

Resultado:

    1,Coca Cola 200ml,1,1,2.50,300
    2,Coca Cola 350ml,1,1,4.50,250
    3,Coca Cola 2 Litros,1,1,9.99,180
    4,Coca Cola 3 Litros,1,1,14.99,120
    5,Pepsi 350ml,1,2,4.00,200
    6,Pepsi 2 Litros,1,2,8.99,150
    7,Guaraná Antarctica 350ml,1,3,4.20,220
    8,Guaraná Antarctica 2 Litros,1,3,8.50,170
    9,Red Bull Energy Drink,1,29,9.90,80
    10,Monster Energy 473ml,1,30,8.90,90
    11,Água Mineral 500ml,1,4,2.00,400
    12,"Água Mineral 1,5 Litros",1,4,3.50,300
    13,Suco de Laranja Integral,1,25,12.90,100
    14,Suco de Uva Integral,1,25,15.90,80
    15,Chá Gelado Limão,1,3,5.90,150
    16,Arroz Branco 5kg,2,4,28.90,250
    17,Arroz Integral 1kg,2,4,8.90,150
    18,Feijão Carioca 1kg,2,4,7.90,200
    19,Macarrão Espaguete 500g,2,24,4.50,300
    20,Macarrão Parafuso 500g,2,24,4.80,280
    21,Açúcar Refinado 1kg,2,11,5.20,220
    22,Sal Refinado 1kg,2,11,2.80,350
    23,Farinha de Trigo 1kg,2,23,5.90,180
    24,Café Tradicional 500g,2,4,18.90,170
    25,Chocolate em Pó,2,4,12.50,120
    26,Achocolatado 400g,2,4,7.90,140
    27,Biscoito Recheado,2,24,3.50,300
    28,Biscoito Integral,2,24,6.90,100
    29,Milho Verde Lata,2,27,4.90,130
    30,Ketchup Tradicional,2,27,8.90,90
    31,Carne Bovina Picanha 1kg,3,8,79.90,60
    32,Carne Bovina Alcatra 1kg,3,8,49.90,80
    33,Carne Moída 1kg,3,8,29.90,100
    34,Frango Inteiro 1kg,3,6,14.90,150
    35,Peito de Frango 1kg,3,6,19.90,130
    36,Linguiça Toscana 1kg,3,7,25.90,90
    37,Costela Bovina 1kg,3,8,39.90,70
    38,Hambúrguer Congelado,3,7,15.90,120
    39,Filé de Frango,3,6,22.90,100
    40,Carne Premium Importada,3,39,199.90,20
    41,Queijo Mussarela 500g,4,6,22.90,100
    42,Presunto 500g,4,7,18.90,120
    43,Mortadela 500g,4,9,12.90,140
    44,Queijo Prato 500g,4,6,24.90,90
    45,Requeijão 200g,4,25,8.90,160
    46,Iogurte Natural,4,25,4.90,200
    47,Iogurte Morango,4,25,5.50,180
    48,Leite Integral 1L,4,26,5.20,250
    49,Leite Desnatado 1L,4,26,5.40,180
    50,Manteiga 200g,4,26,9.90,120
    51,Banana Prata kg,5,40,5.99,200
    52,Maçã Fuji kg,5,40,8.99,150
    53,Laranja kg,5,40,4.99,180
    54,Tomate kg,5,40,7.99,160
    55,Batata kg,5,40,5.49,200
    56,Cenoura kg,5,40,3.99,170
    57,Alface Unidade,5,40,2.99,100
    58,Melancia kg,5,40,3.50,120
    59,Morango Bandeja,5,40,12.90,70
    60,Uva Premium,5,39,19.90,50
    61,Pão Francês Unidade,6,22,0.90,800
    62,Pão de Forma,6,22,7.90,150
    63,Bolo Chocolate,6,22,15.90,80
    64,Bolo Baunilha,6,22,14.90,70
    65,Croissant,6,23,6.90,100
    66,Pão Integral,6,23,8.90,120
    67,Torta Doce,6,22,29.90,40
    68,Salgado Assado,6,23,5.90,150
    69,Pizza Congelada,7,7,18.90,100
    70,Lasanha Congelada,7,7,16.90,120
    71,Batata Frita Congelada,7,7,12.90,150
    72,Nuggets Frango,7,6,14.90,130
    73,Sorvete Chocolate,7,25,19.90,90
    74,Sorvete Morango,7,25,18.90,80
    75,Detergente Ypê,8,11,2.99,500
    76,Sabão em Pó 1kg,8,12,12.90,300
    77,Amaciante Roupa,8,10,8.90,250
    78,Água Sanitária,8,11,5.90,350
    79,Desinfetante,8,10,7.90,280
    80,Esponja Limpeza,8,11,2.50,400
    81,Limpador Multiuso,8,10,9.90,200
    82,Shampoo,9,14,18.90,150
    83,Condicionador,9,14,19.90,130
    84,Sabonete,9,13,3.50,400
    85,Creme Dental,9,13,7.90,250
    86,Escova Dental,9,13,9.90,180
    87,Desodorante,9,14,12.90,200
    88,Perfume Premium,9,39,299.90,20
    89,Ração Cachorro 10kg,10,15,89.90,100
    90,Ração Gato 10kg,10,15,99.90,80
    91,Petisco Cachorro,10,16,15.90,120
    92,Areia Sanitária Gato,10,16,29.90,90
    93,Smartphone Samsung A54,11,17,1800.00,40
    94,Smartphone Samsung S24,11,17,4500.00,20
    95,Televisão LG 50 Polegadas,11,18,3200.00,30
    96,Notebook Dell Inspiron,11,36,3500.00,25
    97,Notebook Lenovo,11,38,2800.00,30
    98,Fone Bluetooth,11,20,199.90,100
    99,Caixa de Som Philips,11,20,299.90,60
    100,Panela Tramontina,12,19,89.90,70
    101,Jogo de Facas,12,19,120.00,40
    102,Liquidificador,12,20,250.00,35
    103,Microondas,12,33,650.00,30
    104,Geladeira,12,35,3500.00,15
    105,Fralda Infantil P,13,10,39.90,100
    106,Fralda Infantil M,13,10,42.90,120
    107,Fralda Infantil G,13,10,45.90,90
    108,Lenço Umedecido,13,10,12.90,150
    109,Chocolate Importado,14,39,49.90,30
    110,Vinho Importado,14,39,120.00,25
    111,Queijo Importado Premium,14,39,199.90,15
    112,Produto Sem Venda 01,2,40,50.00,10
    113,Produto Sem Venda 02,8,40,75.00,5
    114,Produto Sem Venda 03,11,40,900.00,2
    115,Produto Estoque Zero,2,40,20.00,0

