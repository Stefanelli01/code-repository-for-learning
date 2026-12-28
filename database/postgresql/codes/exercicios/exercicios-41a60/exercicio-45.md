Cenário 
    O gerente comercial deseja encontrar produtos vendidos por marcas específicas. 

Objetivo 
    Liste: 
        ● Nome do produto. 
        ● Código da marca. 
    Retorne produtos das marcas: 
        ● Coca-Cola. 
        ● Samsung. 
        ● LG. 

Código

    1°

        SELECT
            nome_marca,
            id_marca
        FROM marcas;

    2°

        SELECT
            nome_produto,
            id_marca
        FROM produtos
        WHERE id_marca IN (1, 18, 17);


Resultado

    1°

        Coca-Cola,1
        Pepsi,2
        Guaraná Antarctica,3
        Nestlé,4
        Lacta,5
        Sadia,6
        Perdigão,7
        Friboi,8
        Aurora,9
        Unilever,10
        Ypê,11
        Omo,12
        Colgate,13
        Nivea,14
        Royal Canin,15
        Pedigree,16
        Samsung,17
        LG,18
        Tramontina,19
        Philips,20
        Panasonic,21
        Bauducco,22
        Panco,23
        Piraquê,24
        Danone,25
        Itambé,26
        Heinz,27
        Kellogg's,28
        Red Bull,29
        Monster,30
        Apple,31
        Motorola,32
        Electrolux,33
        Consul,34
        Brastemp,35
        Dell,36
        HP,37
        Lenovo,38
        ImportPlus,39
        HortiMax,40
        Galax,41
        Hyper X,42
        Delrey,43


    2°

        Coca Cola 200ml,1
        Coca Cola 350ml,1
        Coca Cola 2 Litros,1
        Coca Cola 3 Litros,1
        Smartphone Samsung A54,17
        Smartphone Samsung S24,17
        Televisão LG 50 Polegadas,18


