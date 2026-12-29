Cenário 
    O setor de marketing deseja localizar clientes cujo nome possui a palavra "Silva". 

Objetivo 
    Liste: 
    ● Nome do cliente. 
    ● Estado. 

Código

    SELECT
        nome_cliente,
        estado
    FROM clientes
    WHERE nome_cliente ILIKE '%Silva%';

Resultado

    João Silva,MG
    Renata Silva,RS
