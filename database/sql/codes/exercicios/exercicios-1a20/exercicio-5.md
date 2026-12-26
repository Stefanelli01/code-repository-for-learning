Cenário
    O setor de estoque precisa consultar rapidamente os produtos disponíveis no sistema.

Objetivo
    Liste:
        ● Nome do produto.
        ● Quantidade disponível em estoque.
        Renomeie a coluna de estoque para um nome mais amigável.

Código

    SELECT
        nome_produto,
        estoque AS "Quantidade Disponível"
    FROM produtos;

Resultado

    Coca Cola 200ml,300
    Coca Cola 350ml,250
    Coca Cola 2 Litros,180
    Coca Cola 3 Litros,120
    Pepsi 350ml,200
    Pepsi 2 Litros,150
    Guaraná Antarctica 350ml,220
    Guaraná Antarctica 2 Litros,170
    Red Bull Energy Drink,80
    Monster Energy 473ml,90
    Água Mineral 500ml,400
    "Água Mineral 1,5 Litros",300
    Suco de Laranja Integral,100
    Suco de Uva Integral,80
    Chá Gelado Limão,150
    Arroz Branco 5kg,250
    Arroz Integral 1kg,150
    Feijão Carioca 1kg,200
    Macarrão Espaguete 500g,300
    Macarrão Parafuso 500g,280
    Açúcar Refinado 1kg,220
    Sal Refinado 1kg,350
    Farinha de Trigo 1kg,180
    Café Tradicional 500g,170
    Chocolate em Pó,120
    Achocolatado 400g,140
    Biscoito Recheado,300
    Biscoito Integral,100
    Milho Verde Lata,130
    Ketchup Tradicional,90
    Carne Bovina Picanha 1kg,60
    Carne Bovina Alcatra 1kg,80
    Carne Moída 1kg,100
    Frango Inteiro 1kg,150
    Peito de Frango 1kg,130
    Linguiça Toscana 1kg,90
    Costela Bovina 1kg,70
    Hambúrguer Congelado,120
    Filé de Frango,100
    Carne Premium Importada,20
    Queijo Mussarela 500g,100
    Presunto 500g,120
    Mortadela 500g,140
    Queijo Prato 500g,90
    Requeijão 200g,160
    Iogurte Natural,200
    Iogurte Morango,180
    Leite Integral 1L,250
    Leite Desnatado 1L,180
    Manteiga 200g,120
    Banana Prata kg,200
    Maçã Fuji kg,150
    Laranja kg,180
    Tomate kg,160
    Batata kg,200
    Cenoura kg,170
    Alface Unidade,100
    Melancia kg,120
    Morango Bandeja,70
    Uva Premium,50
    Pão Francês Unidade,800
    Pão de Forma,150
    Bolo Chocolate,80
    Bolo Baunilha,70
    Croissant,100
    Pão Integral,120
    Torta Doce,40
    Salgado Assado,150
    Pizza Congelada,100
    Lasanha Congelada,120
    Batata Frita Congelada,150
    Nuggets Frango,130
    Sorvete Chocolate,90
    Sorvete Morango,80
    Detergente Ypê,500
    Sabão em Pó 1kg,300
    Amaciante Roupa,250
    Água Sanitária,350
    Desinfetante,280
    Esponja Limpeza,400
    Limpador Multiuso,200
    Shampoo,150
    Condicionador,130
    Sabonete,400
    Creme Dental,250
    Escova Dental,180
    Desodorante,200
    Perfume Premium,20
    Ração Cachorro 10kg,100
    Ração Gato 10kg,80
    Petisco Cachorro,120
    Areia Sanitária Gato,90
    Smartphone Samsung A54,40
    Smartphone Samsung S24,20
    Televisão LG 50 Polegadas,30
    Notebook Dell Inspiron,25
    Notebook Lenovo,30
    Fone Bluetooth,100
    Caixa de Som Philips,60
    Panela Tramontina,70
    Jogo de Facas,40
    Liquidificador,35
    Microondas,30
    Geladeira,15
    Fralda Infantil P,100
    Fralda Infantil M,120
    Fralda Infantil G,90
    Lenço Umedecido,150
    Chocolate Importado,30
    Vinho Importado,25
    Queijo Importado Premium,15
    Produto Sem Venda 01,10
    Produto Sem Venda 02,5
    Produto Sem Venda 03,2
    Produto Estoque Zero,0
