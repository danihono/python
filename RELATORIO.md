# Relatório do Projeto — Controle de Gastos Pessoais

## Tema escolhido

Escolhi fazer um controle de gastos pessoais porque é um problema simples e
real: anotar quanto a gente gasta e em quais categorias ajuda a se organizar.
O programa roda inteiro pelo terminal e tem um menu para o usuário navegar
entre as opções.

## Conceitos da disciplina aplicados

**Tipos de dados:** uso textos (`str`) para a descrição e a categoria, números
decimais (`float`) para os valores em reais, números inteiros (`int`) nas
opções do menu e um booleano (`bool`) para controlar o laço principal do
programa.

**Operadores:** uso operadores aritméticos para somar os gastos (`+=`) e
operadores de comparação para encontrar o maior gasto (`>`) e para validar as
opções digitadas pelo usuário.

**Controle de fluxo:** o menu funciona com um laço `while`; uso `for` para
percorrer as listas de gastos e `if/elif/else` para reagir a cada escolha.
Também uso `try/except` para o programa não quebrar quando o usuário digita um
valor inválido.

**Estruturas de dados:** guardo os gastos em uma **lista**, calculo o total por
categoria em um **dicionário** (categoria → valor), defini as categorias fixas
em uma **tupla** e uso um **conjunto** (`set`) para mostrar as categorias
usadas sem repetição.

**Programação orientada a objetos:** criei a classe `Gasto`, que funciona como
o molde, com os atributos `descricao`, `valor` e `categoria` e um método para
mostrar o gasto formatado. Cada gasto que o usuário cadastra é uma instância
dessa classe.

## Biblioteca externa

Usei a biblioteca **tabulate**, instalada com o `pip`. Ela deixa a saída do
terminal mais organizada, montando os dados em tabelas com bordas. Escolhi ela
porque o programa lista vários gastos e a tabela fica bem mais fácil de ler do
que vários `print` soltos.

## Possíveis melhorias

Como o programa guarda tudo na memória, os dados são perdidos ao fechar. Uma
evolução natural seria salvar os gastos em um arquivo para não perder os dados
entre as execuções.
