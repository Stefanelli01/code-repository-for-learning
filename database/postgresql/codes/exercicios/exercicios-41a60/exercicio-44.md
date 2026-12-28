Cenário 
    A equipe de marketing quer encontrar clientes cujo nome começa com a letra "A". 

Objetivo 
    Liste: 
        ● Nome do cliente. 
        ● Cidade. 

Código

    SELECT
        nome_cliente,
        cidade
    FROM clientes
    WHERE nome_cliente ILIKE 'A%';

Resultado

    Ana Souza,Curitiba
    Amanda Ribeiro,Curitiba
    André Ferreira,Rio de Janeiro
    Aline Ribeiro,Fortaleza
    Alexandre Souza,Fortaleza