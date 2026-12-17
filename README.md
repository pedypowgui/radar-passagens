    # Radar de Preço e Passagens

    ## O que esse projeto faz
    Esse projeto existe para ajudar a empresa PassHub com o processo de curadoria de preços de passagens. 

    A ideia é centralizar informações dos valores das passagens, manter um histórico desses preços e, a partir dos dados adquiridos, identificar e mostrar ao usuário se o preço atual está acima da média, abaixo ou dentro do valor padrão.

    ## Quem é o usuário
    O principal usuário do sistema é o viajante que busca o valor mais acessível para pagar em suas passagens de maneira rápida e eficaz, porém, não sabe como encontrar essas informações e quer saber se a cotação atual da passagem é um bom ou mau negócio.

## Checkpoint 1 - Quem é a PassHub

A PassHub é uma startup que faz a curadoria de preços de passagens, ela utiliza IA para centralizar informações, como o preço. A empresa visa facilitar a busca do usuário por passagens mais baratas e custo-benefício. O principal cliente da PassHub é o viajante que busca ter a maior economia possível em uma viagem.

O preço de passagens têm essa grande variância de preço porque as companhias ajustam os valores em tempo real, de acordo com a procura, quantidade de assentos restantes, época do ano e data da viagem.

Ao propor esse desafio a PassHub promove tanto a evolução de sua empresa quanto de estudantes que buscam a primeira oportunidade no mercado de trabalho. Isso porque ela pode testar diversas soluções reais ao mesmo tempo e, futuramente, adaptá-las ao ambiente real da empresa. Com o desafio, estudantes também têm a chance de ter uma experiência para colocar em seu repertório ou atuar na própria empresa.

## Checkpoint 2 - Entendendo o problema

O usuário que acessa o sistema procura as passagens mais baratas para um lugar que ele deseja. Assim, as passagens da tela inicial da aplicação devem ser baseadas no perfil do usuário, proporcionando uma recomendação mais precisa com base nos seus gostos e preços. Essa prática também elimina o trabalho de se redirecionar a outra aba do sistema para pesquisar uma viagem específica. Caso o usuário esteja acessando pela primeira vez o sistema ou ainda não tenha informações suficientes para essa recomendação, a ideia principal é recomendar as passagens com maiores baixas nos preços, captando assim sua atenção.

A classificação dos preços das passagens será realizada com base nas seguintes regras: valor igual ou menor que 15% da média dos últimos 3 meses é um bom preço; Valor entre 5% e 14,99% abaixo da média é um preço aceitável; Valor entre 5% abaixo e 5% acima da média é o preço padrão; Valor superior a 5% acima da média é um preço elevado. O impacto de um erro desse sistema pode trazer altos prejuízos tanto para o cliente quanto para a empresa, para isso, um histórico acessível ao usuário com os preços da passagem nos últimos 3 meses se faz essencial, para que em caso de dúvidas ele consiga realizar uma consulta manual e não tenha grandes prejuízos.

## Checkpoint 3 - Explorando os dados

Sobre os dados eu fiz o planejamento de duas tabelas, uma das rotas, que armazenará a origen, destino, preço médio e o id da rota com auto increment. A outra tabela é para as viagens, e armazenará o id do voo, id da rota como chave estrangeira, companhia, data e preço. Essa separação foi realizada para ter maior facilidade na busca dos dados, além de economia de espaço de armazenamento.

Com os dados podemos perceber que existem 1008 registros e um total de 6 rotas, considerando as difentes combinações de origem e destino, apenas a companhia AeroSul faz a rota CNF -> SSA e existem apenas 4 companhias (RotaBrasil, AeroSul, VoeJá e CeuLinhas)