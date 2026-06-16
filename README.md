# Controle de Gastos Pessoais

Programa de terminal, em Python, para registrar e acompanhar gastos pessoais.
Projeto final da disciplina de Programação em Python.

## O que o programa faz

Pelo menu, o usuário pode:

- Adicionar um gasto (descrição, valor e categoria)
- Listar todos os gastos em uma tabela, com o total geral
- Ver o total gasto por categoria
- Descobrir qual foi o maior gasto
- Ver quais categorias já foram usadas

## Como executar do zero

1. Clone o repositório e entre na pasta:

   ```
   git clone <link-do-seu-repositorio>
   cd controle_gastos
   ```

2. (Opcional, mas recomendado) Crie e ative um ambiente virtual:

   ```
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # Linux / macOS
   source venv/bin/activate
   ```

3. Instale as dependências:

   ```
   pip install -r requirements.txt
   ```

4. Rode o programa:

   ```
   python controle_gastos.py
   ```

## Dependências

- **tabulate** — usada para exibir os gastos em tabelas organizadas no terminal.

As versões estão registradas no arquivo `requirements.txt`.
