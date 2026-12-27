Cenário
    O setor de compras precisa localizar produtos pertencentes a algumas categorias específicas.

Objetivo
    Liste:
        ● Nome do produto.
        ● Código da categoria.
    Retorne produtos das categorias:
        ● Bebidas.
        ● Alimentos.
        ● Carnes.

Código

1° Para descobrir os ids de cada categoria

    SELECT
        id_categoria,
        nome_categoria
    FROM categorias;

2°

    SELECT
        nome_produto,
        id_categoria
    FROM produtos
    WHERE id_categoria IN(1,2,3);


Resultado

1° 
    1,Bebidas
    2,Alimentos
    3,Carnes
    4,Frios
    5,Hortifruti
    6,Padaria
    7,Congelados
    8,Limpeza
    9,Higiene Pessoal
    10,Pet Shop
    11,Eletrônicos
    12,Utilidades Domésticas
    13,Bebê
    14,Importados
    15,Categoria Sem Produtos

2°

    Coca Cola 200ml,1
    Coca Cola 350ml,1
    Coca Cola 2 Litros,1
    Coca Cola 3 Litros,1
    Pepsi 350ml,1
    Pepsi 2 Litros,1
    Guaraná Antarctica 350ml,1
    Guaraná Antarctica 2 Litros,1
    Red Bull Energy Drink,1
    Monster Energy 473ml,1
    Água Mineral 500ml,1
    "Água Mineral 1,5 Litros",1
    Suco de Laranja Integral,1
    Suco de Uva Integral,1
    Chá Gelado Limão,1
    Arroz Branco 5kg,2
    Arroz Integral 1kg,2
    Feijão Carioca 1kg,2
    Macarrão Espaguete 500g,2
    Macarrão Parafuso 500g,2
    Açúcar Refinado 1kg,2
    Sal Refinado 1kg,2
    Farinha de Trigo 1kg,2
    Café Tradicional 500g,2
    Chocolate em Pó,2
    Achocolatado 400g,2
    Biscoito Recheado,2
    Biscoito Integral,2
    Milho Verde Lata,2
    Ketchup Tradicional,2
    Carne Bovina Picanha 1kg,3
    Carne Bovina Alcatra 1kg,3
    Carne Moída 1kg,3
    Frango Inteiro 1kg,3
    Peito de Frango 1kg,3
    Linguiça Toscana 1kg,3
    Costela Bovina 1kg,3
    Hambúrguer Congelado,3
    Filé de Frango,3
    Carne Premium Importada,3
    Produto Sem Venda 01,2
    Produto Estoque Zero,2
