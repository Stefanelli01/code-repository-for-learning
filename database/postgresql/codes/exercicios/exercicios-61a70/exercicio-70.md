Cenário 
    O setor administrativo deseja visualizar todos os funcionários organizados alfabeticamente. 

Objetivo 
    Liste: 
        ● Nome do funcionário. 
        ● Cargo. 
    Ordene pelo nome do funcionário. 

Código

    SELECT DISTINCT
        nome_funcionario,
        cargo
    FROM funcionarios
    ORDER BY nome_funcionario ASC;

Resultado

    Amanda Carvalho Lima,Vendedora
    Ana Beatriz Costa,Vendedora
    Beatriz Souza Lima,Caixa
    Bruno Ferreira Santos,Caixa
    Camila Rodrigues Lima,Vendedora
    Carlos Eduardo Almeida,Gerente Geral
    Carolina Mendes,Auxiliar Estoque
    Daniel Costa,Separador
    Diego Martins Oliveira,Caixa
    Felipe Rodrigues Silva,Caixa
    Fernanda Oliveira Souza,Gerente Loja
    Funcionário Sem Venda 01,Auxiliar
    Funcionário Sem Venda 02,Auxiliar
    Funcionário Sem Venda 03,Caixa
    Funcionário Sem Venda 04,Vendedor
    Funcionário Sem Venda 05,Vendedor
    Gustavo Oliveira Santos,Vendedor
    Isabela Rocha,Repositor
    João Pedro Santos,Vendedor
    Juliana Ferreira Lima,Supervisora
    Larissa Martins Rocha,Vendedora
    Lucas Henrique Alves,Vendedor
    Marcos Antônio Silva,Supervisor
    Maria Clara Oliveira,Vendedora
    Patricia Alves Costa,Caixa
    Pedro Henrique Souza,Vendedor
    Rafael Mendes Silva,Vendedor
    Ricardo Martins Costa,Gerente Comercial
    Roberto Almeida,Auxiliar Estoque
    Thiago Fernandes,Repositor
