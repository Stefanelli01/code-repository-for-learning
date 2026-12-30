Cenário 
    O setor de estoque deseja criar uma lista dos produtos organizados pelo nome para facilitar a conferência. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Categoria. 
        ● Estoque. 
    Ordene pelo nome do produto em ordem alfabética. 

Código

    SELECT 
        nome_produto,
        id_categoria,
        estoque
    FROM produtos
    ORDER BY nome_produto ASC;

Resultado

    Achocolatado 400g,2,140
    Açúcar Refinado 1kg,2,220
    "Água Mineral 1,5 Litros",1,300
    Água Mineral 500ml,1,400
    Água Sanitária,8,350
    Alface Unidade,5,100
    Amaciante Roupa,8,250
    Areia Sanitária Gato,10,90
    Arroz Branco 5kg,2,250
    Arroz Integral 1kg,2,150
    Banana Prata kg,5,200
    Batata Frita Congelada,7,150
    Batata kg,5,200
    Biscoito Integral,2,100
    Biscoito Recheado,2,300
    Bolo Baunilha,6,70
    Bolo Chocolate,6,80
    Café Tradicional 500g,2,170
    Caixa de Som Philips,11,60
    Carne Bovina Alcatra 1kg,3,80
    Carne Bovina Picanha 1kg,3,60
    Carne Moída 1kg,3,100
    Carne Premium Importada,3,20
    Cenoura kg,5,170
    Chá Gelado Limão,1,150
    Chocolate em Pó,2,120
    Chocolate Importado,14,30
    Coca Cola 2 Litros,1,180
    Coca Cola 200ml,1,300
    Coca Cola 3 Litros,1,120
    Coca Cola 350ml,1,250
    Condicionador,9,130
    Costela Bovina 1kg,3,70
    Creme Dental,9,250
    Croissant,6,100
    Desinfetante,8,280
    Desodorante,9,200
    Detergente Ypê,8,500
    Escova Dental,9,180
    Esponja Limpeza,8,400
    Farinha de Trigo 1kg,2,180
    Feijão Carioca 1kg,2,200
    Filé de Frango,3,100
    Fone Bluetooth,11,100
    Fralda Infantil G,13,90
    Fralda Infantil M,13,120
    Fralda Infantil P,13,100
    Frango Inteiro 1kg,3,150
    Geladeira,12,15
    Guaraná Antarctica 2 Litros,1,170
    Guaraná Antarctica 350ml,1,220
    Hambúrguer Congelado,3,120
    Iogurte Morango,4,180
    Iogurte Natural,4,200
    Jogo de Facas,12,40
    Ketchup Tradicional,2,90
    Laranja kg,5,180
    Lasanha Congelada,7,120
    Leite Desnatado 1L,4,180
    Leite Integral 1L,4,250
    Lenço Umedecido,13,150
    Limpador Multiuso,8,200
    Linguiça Toscana 1kg,3,90
    Liquidificador,12,35
    Maçã Fuji kg,5,150
    Macarrão Espaguete 500g,2,300
    Macarrão Parafuso 500g,2,280
    Manteiga 200g,4,120
    Melancia kg,5,120
    Microondas,12,30
    Milho Verde Lata,2,130
    Monster Energy 473ml,1,90
    Morango Bandeja,5,70
    Mortadela 500g,4,140
    Notebook Dell Inspiron,11,25
    Notebook Lenovo,11,30
    Nuggets Frango,7,130
    Panela Tramontina,12,70
    Pão de Forma,6,150
    Pão Francês Unidade,6,800
    Pão Integral,6,120
    Peito de Frango 1kg,3,130
    Pepsi 2 Litros,1,150
    Pepsi 350ml,1,200
    Perfume Premium,9,20
    Petisco Cachorro,10,120
    Pizza Congelada,7,100
    Presunto 500g,4,120
    Produto Estoque Zero,2,0
    Produto Sem Venda 01,2,10
    Produto Sem Venda 02,8,5
    Produto Sem Venda 03,11,2
    Queijo Importado Premium,14,15
    Queijo Mussarela 500g,4,100
    Queijo Prato 500g,4,90
    Ração Cachorro 10kg,10,100
    Ração Gato 10kg,10,80
    Red Bull Energy Drink,1,80
    Requeijão 200g,4,160
    Sabão em Pó 1kg,8,300
    Sabonete,9,400
    Sal Refinado 1kg,2,350
    Salgado Assado,6,150
    Shampoo,9,150
    Smartphone Samsung A54,11,40
    Smartphone Samsung S24,11,20
    Sorvete Chocolate,7,90
    Sorvete Morango,7,80
    Suco de Laranja Integral,1,100
    Suco de Uva Integral,1,80
    Televisão LG 50 Polegadas,11,30
    Tomate kg,5,160
    Torta Doce,6,40
    Uva Premium,5,50
    Vinho Importado,14,25
