Cenário 
    O gerente de estoque quer identificar produtos que possuem maior quantidade disponível. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Estoque. 
    Retorne apenas os 20 produtos com maior estoque. 

Código

    SELECT DISTINCT
        nome_produto,
        estoque
    FROM produtos
    ORDER BY estoque DESC
    LIMIT 20;

Resultado

    Pão Francês Unidade,800
    Detergente Ypê,500
    Água Mineral 500ml,400
    Esponja Limpeza,400
    Sabonete,400
    Água Sanitária,350
    Sal Refinado 1kg,350
    "Água Mineral 1,5 Litros",300
    Biscoito Recheado,300
    Coca Cola 200ml,300
    Macarrão Espaguete 500g,300
    Sabão em Pó 1kg,300
    Desinfetante,280
    Macarrão Parafuso 500g,280
    Amaciante Roupa,250
    Arroz Branco 5kg,250
    Coca Cola 350ml,250
    Creme Dental,250
    Leite Integral 1L,250
    Açúcar Refinado 1kg,220
