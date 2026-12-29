Cenário 
    O setor de compras deseja identificar quais produtos possuem maior quantidade disponível no estoque. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Estoque. 
    Retorne os produtos com maior estoque primeiro. 

Código

    SELECT
        nome_produto,
        estoque
    FROM produtos
    ORDER BY estoque DESC;

Resultado

    Pão Francês Unidade,800
    Detergente Ypê,500
    Esponja Limpeza,400
    Sabonete,400
    Água Mineral 500ml,400
    Água Sanitária,350
    Sal Refinado 1kg,350
    Coca Cola 200ml,300
    "Água Mineral 1,5 Litros",300
    Biscoito Recheado,300
    Sabão em Pó 1kg,300
    Macarrão Espaguete 500g,300
    Macarrão Parafuso 500g,280
    Desinfetante,280
    Leite Integral 1L,250
    Amaciante Roupa,250
    Coca Cola 350ml,250
    Creme Dental,250
    Arroz Branco 5kg,250
    Guaraná Antarctica 350ml,220
    Açúcar Refinado 1kg,220
    Pepsi 350ml,200
    Iogurte Natural,200
    Batata kg,200
    Limpador Multiuso,200
    Feijão Carioca 1kg,200
    Banana Prata kg,200
    Desodorante,200
    Coca Cola 2 Litros,180
    Iogurte Morango,180
    Leite Desnatado 1L,180
    Farinha de Trigo 1kg,180
    Laranja kg,180
    Escova Dental,180
    Cenoura kg,170
    Guaraná Antarctica 2 Litros,170
    Café Tradicional 500g,170
    Requeijão 200g,160
    Tomate kg,160
    Pepsi 2 Litros,150
    Frango Inteiro 1kg,150
    Pão de Forma,150
    Shampoo,150
    Lenço Umedecido,150
    Salgado Assado,150
    Maçã Fuji kg,150
    Arroz Integral 1kg,150
    Chá Gelado Limão,150
    Batata Frita Congelada,150
    Achocolatado 400g,140
    Mortadela 500g,140
    Milho Verde Lata,130
    Peito de Frango 1kg,130
    Condicionador,130
    Nuggets Frango,130
    Coca Cola 3 Litros,120
    Chocolate em Pó,120
    Hambúrguer Congelado,120
    Manteiga 200g,120
    Pão Integral,120
    Petisco Cachorro,120
    Presunto 500g,120
    Fralda Infantil M,120
    Melancia kg,120
    Lasanha Congelada,120
    Suco de Laranja Integral,100
    Biscoito Integral,100
    Carne Moída 1kg,100
    Filé de Frango,100
    Croissant,100
    Ração Cachorro 10kg,100
    Queijo Mussarela 500g,100
    Pizza Congelada,100
    Fralda Infantil P,100
    Fone Bluetooth,100
    Alface Unidade,100
    Linguiça Toscana 1kg,90
    Queijo Prato 500g,90
    Sorvete Chocolate,90
    Fralda Infantil G,90
    Areia Sanitária Gato,90
    Ketchup Tradicional,90
    Monster Energy 473ml,90
    Red Bull Energy Drink,80
    Suco de Uva Integral,80
    Carne Bovina Alcatra 1kg,80
    Bolo Chocolate,80
    Sorvete Morango,80
    Ração Gato 10kg,80
    Costela Bovina 1kg,70
    Bolo Baunilha,70
    Panela Tramontina,70
    Morango Bandeja,70
    Carne Bovina Picanha 1kg,60
    Caixa de Som Philips,60
    Uva Premium,50
    Torta Doce,40
    Jogo de Facas,40
    Smartphone Samsung A54,40
    Liquidificador,35
    Microondas,30
    Televisão LG 50 Polegadas,30
    Notebook Lenovo,30
    Chocolate Importado,30
    Vinho Importado,25
    Notebook Dell Inspiron,25
    Carne Premium Importada,20
    Perfume Premium,20
    Smartphone Samsung S24,20
    Geladeira,15
    Queijo Importado Premium,15
    Produto Sem Venda 01,10
    Produto Sem Venda 02,5
    Produto Sem Venda 03,2
    Produto Estoque Zero,0
