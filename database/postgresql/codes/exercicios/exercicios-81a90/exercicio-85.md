Cenário 
    O setor administrativo deseja consultar os funcionários organizados por cargo e salário. 

Objetivo 
    Liste: 
        ● Nome do funcionário. 
        ● Cargo. 
        ● Salário. 
    Ordene: 
        1. Pelo cargo em ordem alfabética. 
        2. Pelo salário do maior para o menor dentro de cada cargo. 

Código

    SELECT
        nome_funcionario,
        cargo,
        salario
    FROM funcionarios
    ORDER BY cargo ASC, salario DESC;

Resultado

    Funcionário Sem Venda 02,Auxiliar,2050.00
    Funcionário Sem Venda 01,Auxiliar,2000.00
    Carolina Mendes,Auxiliar Estoque,2300.00
    Roberto Almeida,Auxiliar Estoque,2200.00
    Felipe Rodrigues Silva,Caixa,2600.00
    Patricia Alves Costa,Caixa,2500.00
    Beatriz Souza Lima,Caixa,2450.00
    Funcionário Sem Venda 03,Caixa,2400.00
    Bruno Ferreira Santos,Caixa,2400.00
    Diego Martins Oliveira,Caixa,2350.00
    Ricardo Martins Costa,Gerente Comercial,7800.00
    Carlos Eduardo Almeida,Gerente Geral,8500.00
    Fernanda Oliveira Souza,Gerente Loja,7200.00
    Isabela Rocha,Repositor,2150.00
    Thiago Fernandes,Repositor,2100.00
    Daniel Costa,Separador,2250.00
    Marcos Antônio Silva,Supervisor,5200.00
    Juliana Ferreira Lima,Supervisora,5500.00
    Gustavo Oliveira Santos,Vendedor,3600.00
    Rafael Mendes Silva,Vendedor,3500.00
    Pedro Henrique Souza,Vendedor,3400.00
    Lucas Henrique Alves,Vendedor,3300.00
    João Pedro Santos,Vendedor,3200.00
    Funcionário Sem Venda 05,Vendedor,3100.00
    Funcionário Sem Venda 04,Vendedor,3000.00
    Larissa Martins Rocha,Vendedora,3250.00
    Camila Rodrigues Lima,Vendedora,3150.00
    Maria Clara Oliveira,Vendedora,3100.00
    Amanda Carvalho Lima,Vendedora,3050.00
    Ana Beatriz Costa,Vendedora,3000.00
