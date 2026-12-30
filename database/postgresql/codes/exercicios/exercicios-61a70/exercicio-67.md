Cenário 
    O setor de marketing deseja saber quais estados aparecem nos clientes VIP. 

Objetivo 
    Liste: 
        ● Estado. 
    Retorne os estados sem repetição. 

Código

    SELECT DISTINCT 
        estado,
        nome_cliente
    FROM clientes
    WHERE nome_cliente ILIKE '%Vip%';

Resultado

    CE,Cliente VIP 08
    BA,Cliente VIP 14
    RJ,Cliente VIP 03
    MG,Cliente VIP 01
    PE,Cliente VIP 15
    PR,Cliente VIP 04
    CE,Cliente VIP 17
    BA,Cliente VIP 05
    RS,Cliente VIP 18
    RJ,Cliente VIP 12
    SP,Cliente VIP 20
    PR,Cliente VIP 13
    MG,Cliente VIP 10
    SP,Cliente VIP 02
    DF,Cliente VIP 16
    RS,Cliente VIP 09
    SP,Cliente VIP 11
    MG,Cliente VIP 19
    DF,Cliente VIP 07
    PE,Cliente VIP 06
