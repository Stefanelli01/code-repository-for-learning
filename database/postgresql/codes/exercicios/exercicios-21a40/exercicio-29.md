Cenário
    A equipe de vendas precisa encontrar todos os clientes cadastrados no estado de Minas Gerais.

Objetivo
    Liste:
        ● Nome do cliente.
        ● Cidade.
        ● Estado.
    Retorne apenas clientes de MG.

Código

    SELECT
        nome_cliente,
        cidade,
        estado
    FROM clientes
    WHERE estado = 'MG';

Resultado

    João Silva,Belo Horizonte,MG
    Pedro Costa,Belo Horizonte,MG
    Marcos Pereira,Belo Horizonte,MG
    Beatriz Oliveira,Belo Horizonte,MG
    Henrique Castro,Belo Horizonte,MG
    Natália Costa,Belo Horizonte,MG
    Vitor Fernandes,Belo Horizonte,MG
    Cliente VIP 01,Belo Horizonte,MG
    Cliente VIP 10,Belo Horizonte,MG
    Cliente VIP 19,Belo Horizonte,MG
    Cliente Ocasião 02,Uberlândia,MG
    Cliente Sem Compra 02,Uberlândia,MG
