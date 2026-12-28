Cenário 
    O setor de compras deseja identificar produtos que possuem preço entre R$ 50 e R$ 200. 

Objetivo 
    Liste: 
        ● Produto. 
        ● Preço. 

Código

    SELECT
        nome_produto,
        preco
    FROM produtos
    WHERE preco > 50 AND preco < 200;

Resultado

    Carne Bovina Picanha 1kg,79.90
    Carne Premium Importada,199.90
    Ração Cachorro 10kg,89.90
    Ração Gato 10kg,99.90
    Fone Bluetooth,199.90
    Panela Tramontina,89.90
    Jogo de Facas,120.00
    Vinho Importado,120.00
    Queijo Importado Premium,199.90
    Produto Sem Venda 02,75.00
