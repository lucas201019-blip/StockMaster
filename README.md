StockMaster
Esse é o meu primeiro projeto prático em Python. Fiz esse sistema para testar o que estou aprendendo na faculdade de ADS e ver como as coisas funcionam na prática, saindo um pouco da teoria.
A ideia foi criar um controle de estoque.

O que eu coloquei em prática:

Menu interativo: Criei um sistema que roda no terminal e aceita comandos para cada função.

Banco de dados em JSON: Aprendi a salvar os dados em um arquivo para não perder nada quando fechar o programa.

Integração com Excel: Usei a biblioteca Pandas para gerar uma planilha automática sempre que o estoque é atualizado.

Lógica de movimentação: Fiz o sistema calcular entradas e saídas e travar caso o estoque vá ficar negativo.

O que o sistema faz:

Cadastra produtos com nome, preço e quantidade.

Lista tudo o que tem no estoque de um jeito organizado, mostrando o total por item.

Dá entrada e saída de mercadoria.

Exporta os dados para um arquivo CSV (Excel) automaticamente.

Avisa quando um produto está com poucas unidades.

Ferramentas:
Python 3.14
Pandas
JSON