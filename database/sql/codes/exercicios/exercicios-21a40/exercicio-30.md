Cenário
    O marketing deseja criar uma ação para clientes cadastrados em São Paulo.

Objetivo
    Liste:
        ● Nome do cliente.
        ● Cidade.
    Retorne apenas clientes da cidade de São Paulo.

Código

    SELECT
        nome_cliente,
        cidade
    FROM clientes
    WHERE cidade = 'São Paulo';

Resultado

    Maria Oliveira,São Paulo
    Patricia Almeida,São Paulo
    Rodrigo Alves,São Paulo
    Leticia Ramos,São Paulo
    Caio Mendes,São Paulo
    Clara Mendes,São Paulo
    Cliente VIP 02,São Paulo
    Cliente VIP 11,São Paulo
    Cliente VIP 20,São Paulo
