Cenário 
    O setor de estoque precisa consultar os produtos com menor quantidade disponível para priorizar reposição. 

Objetivo 
    Liste: 
        ● Nome do produto.  
        ● Estoque. 
    Ordene do menor estoque para o maior. 

Código

    SELECT
        nome_produto,
        estoque
    FROM produtos
    ORDER BY preco ASC;

Resultado

    Pão Francês Unidade,800
    Água Mineral 500ml,400
    Coca Cola 200ml,300
    Esponja Limpeza,400
    Sal Refinado 1kg,350
    Alface Unidade,100
    Detergente Ypê,500
    Melancia kg,120
    Sabonete,400
    "Água Mineral 1,5 Litros",300
    Biscoito Recheado,300
    Cenoura kg,170
    Pepsi 350ml,200
    Guaraná Antarctica 350ml,220
    Macarrão Espaguete 500g,300
    Coca Cola 350ml,250
    Macarrão Parafuso 500g,280
    Milho Verde Lata,130
    Iogurte Natural,200
    Laranja kg,180
    Açúcar Refinado 1kg,220
    Leite Integral 1L,250
    Leite Desnatado 1L,180
    Batata kg,200
    Iogurte Morango,180
    Chá Gelado Limão,150
    Farinha de Trigo 1kg,180
    Água Sanitária,350
    Salgado Assado,150
    Banana Prata kg,200
    Biscoito Integral,100
    Croissant,100
    Pão de Forma,150
    Achocolatado 400g,140
    Desinfetante,280
    Creme Dental,250
    Feijão Carioca 1kg,200
    Tomate kg,160
    Guaraná Antarctica 2 Litros,170
    Requeijão 200g,160
    Amaciante Roupa,250
    Arroz Integral 1kg,150
    Pão Integral,120
    Ketchup Tradicional,90
    Monster Energy 473ml,90
    Pepsi 2 Litros,150
    Maçã Fuji kg,150
    Manteiga 200g,120
    Limpador Multiuso,200
    Red Bull Energy Drink,80
    Escova Dental,180
    Coca Cola 2 Litros,180
    Chocolate em Pó,120
    Sabão em Pó 1kg,300
    Suco de Laranja Integral,100
    Lenço Umedecido,150
    Mortadela 500g,140
    Morango Bandeja,70
    Batata Frita Congelada,150
    Desodorante,200
    Nuggets Frango,130
    Frango Inteiro 1kg,150
    Bolo Baunilha,70
    Coca Cola 3 Litros,120
    Hambúrguer Congelado,120
    Bolo Chocolate,80
    Petisco Cachorro,120
    Suco de Uva Integral,80
    Lasanha Congelada,120
    Sorvete Morango,80
    Shampoo,150
    Presunto 500g,120
    Pizza Congelada,100
    Café Tradicional 500g,170
    Sorvete Chocolate,90
    Condicionador,130
    Peito de Frango 1kg,130
    Uva Premium,50
    Produto Estoque Zero,0
    Filé de Frango,100
    Queijo Mussarela 500g,100
    Queijo Prato 500g,90
    Linguiça Toscana 1kg,90
    Arroz Branco 5kg,250
    Areia Sanitária Gato,90
    Carne Moída 1kg,100
    Torta Doce,40
    Fralda Infantil P,100
    Costela Bovina 1kg,70
    Fralda Infantil M,120
    Fralda Infantil G,90
    Chocolate Importado,30
    Carne Bovina Alcatra 1kg,80
    Produto Sem Venda 01,10
    Produto Sem Venda 02,5
    Carne Bovina Picanha 1kg,60
    Panela Tramontina,70
    Ração Cachorro 10kg,100
    Ração Gato 10kg,80
    Vinho Importado,25
    Jogo de Facas,40
    Carne Premium Importada,20
    Queijo Importado Premium,15
    Fone Bluetooth,100
    Liquidificador,35
    Perfume Premium,20
    Caixa de Som Philips,60
    Microondas,30
    Produto Sem Venda 03,2
    Smartphone Samsung A54,40
    Notebook Lenovo,30
    Televisão LG 50 Polegadas,30
    Geladeira,15
    Notebook Dell Inspiron,25
    Smartphone Samsung S24,20
