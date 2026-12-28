Cenário 
    O gerente quer identificar clientes que não pertencem aos principais estados de atuação. 

Objetivo 
    Liste: 
        ● Nome do cliente. 
        ● Estado. 
    Retorne clientes que não sejam dos estados: 
        ● MG. 
        ● SP. 
        ● RJ. 

Código

    SELECT
        nome_cliente,
        estado
    FROM clientes
    WHERE estado NOT IN('SP', 'MG', 'RJ');

Resultado

    | nome\_cliente | estado |
    | :--- | :--- |
    | Ana Souza | PR |
    | Juliana Alves | BA |
    | Fernanda Lima | PE |
    | Ricardo Mendes | DF |
    | Lucas Martins | CE |
    | Camila Rocha | RS |
    | Amanda Ribeiro | PR |
    | Bruno Carvalho | BA |
    | Larissa Fernandes | PE |
    | Felipe Rodrigues | DF |
    | Gabriela Martins | CE |
    | Thiago Santos | RS |
    | Eduardo Lima | PR |
    | Isabela Costa | BA |
    | Gustavo Mendes | PE |
    | Mariana Rocha | DF |
    | Daniel Martins | CE |
    | Renata Silva | RS |
    | Bianca Moreira | PR |
    | Diego Martins | BA |
    | Camila Fernandes | PE |
    | Vinicius Souza | DF |
    | Aline Ribeiro | CE |
    | Leonardo Alves | RS |
    | João Pedro Lima | PR |
    | Sabrina Martins | BA |
    | Murilo Santos | PE |
    | Helena Oliveira | DF |
    | Alexandre Souza | CE |
    | Melissa Carvalho | RS |
    | Laura Martins | PR |
    | Cliente VIP 04 | PR |
    | Cliente VIP 05 | BA |
    | Cliente VIP 06 | PE |
    | Cliente VIP 07 | DF |
    | Cliente VIP 08 | CE |
    | Cliente VIP 09 | RS |
    | Cliente VIP 13 | PR |
    | Cliente VIP 14 | BA |
    | Cliente VIP 15 | PE |
    | Cliente VIP 16 | DF |
    | Cliente VIP 17 | CE |
    | Cliente VIP 18 | RS |
    | Cliente Ocasião 04 | PR |
    | Cliente Ocasião 05 | AL |
    | Cliente Ocasião 06 | RN |
    | Cliente Ocasião 07 | PB |
    | Cliente Ocasião 08 | ES |
    | Cliente Ocasião 09 | GO |
    | Cliente Ocasião 10 | AM |
    | Cliente Sem Compra 04 | PR |
    | Cliente Sem Compra 05 | AL |
    | Cliente Sem Compra 06 | RN |
    | Cliente Sem Compra 07 | ES |
    | Cliente Sem Compra 08 | GO |
    | Cliente Sem Compra 09 | AM |
    | Cliente Sem Compra 10 | PA |
