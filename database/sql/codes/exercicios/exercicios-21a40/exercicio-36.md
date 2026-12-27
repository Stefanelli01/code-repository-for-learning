Cenário
    O gerente comercial deseja localizar funcionários que possuem cargos de liderança.

Objetivo
    Liste:
        ● Nome do funcionário.
        ● Cargo.
    Retorne funcionários com os cargos:
        ● Gerente Geral.
        ● Gerente Loja.
        ● Gerente Comercial.

Código

    SELECT
        nome_funcionario,
        cargo
    FROM funcionarios
    WHERE cargo IN('Gerente Geral', 'Gerente Loja', 'Gerente Comercial');

Resultado

    Carlos Eduardo Almeida,Gerente Geral
    Fernanda Oliveira Souza,Gerente Loja
    Ricardo Martins Costa,Gerente Comercial
