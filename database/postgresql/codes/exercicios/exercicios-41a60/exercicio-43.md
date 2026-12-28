Cenário 
    O gerente de estoque deseja localizar produtos que possuem estoque entre 100 e 200 unidades. 

Objetivo 
    Liste: 
        ● Produto. 
        ● Estoque. 

Código

    SELECT
        nome_produto,
        estoque
    FROM produtos
    WHERE estoque > 100 AND estoque < 200;

Resultado

    Coca Cola 2 Litros,180
    Coca Cola 3 Litros,120
    Pepsi 2 Litros,150
    Guaraná Antarctica 2 Litros,170
    Chá Gelado Limão,150
    Arroz Integral 1kg,150
    Farinha de Trigo 1kg,180
    Café Tradicional 500g,170
    Chocolate em Pó,120
    Achocolatado 400g,140
    Milho Verde Lata,130
    Frango Inteiro 1kg,150
    Peito de Frango 1kg,130
    Hambúrguer Congelado,120
    Presunto 500g,120
    Mortadela 500g,140
    Requeijão 200g,160
    Iogurte Morango,180
    Leite Desnatado 1L,180
    Manteiga 200g,120
    Maçã Fuji kg,150
    Laranja kg,180
    Tomate kg,160
    Cenoura kg,170
    Melancia kg,120
    Pão de Forma,150
    Pão Integral,120
    Salgado Assado,150
    Lasanha Congelada,120
    Batata Frita Congelada,150
    Nuggets Frango,130
    Shampoo,150
    Condicionador,130
    Escova Dental,180
    Petisco Cachorro,120
    Fralda Infantil M,120
    Lenço Umedecido,150
