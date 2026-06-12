# Resultados Esperados - Parte 2: SQL

Este documento apresenta os resultados esperados para as consultas SQL propostas na Parte 2 da avaliação, com base nos dados de exemplo fornecidos no `schema.sql` e nas lógicas implementadas em `consultas.sql`.

## Dados de Exemplo

Para a execução das consultas, foram utilizadas as seguintes tabelas e dados:

### Tabela `Produtos`

| ID_Produto | Nome_Produto | Preco_Unitario |
|:-----------|:-------------|:---------------|
| 1          | Arroz        | 15.00          |
| 2          | Feijao       | 8.00           |
| 3          | Oleo         | 5.00           |

### Tabela `Compras`

| ID_Compra | ID_Produto | Quantidade |
|:----------|:-----------|:-----------|
| 101       | 1          | 2          |
| 102       | 2          | 1          |
| 103       | 3          | 3          |

## Questão 1: Valor total de cada compra

**Objetivo:** Retornar o ID da compra, nome do produto, quantidade comprada, preço unitário e o valor total de cada item na compra.

**Resultado Esperado:**

| ID_Compra | Nome_Produto | Quantidade | Preco_Unitario | Valor_Total |
|:----------|:-------------|:-----------|:---------------|:------------|
| 101       | Arroz        | 2          | 15.00          | 30.00       |
| 102       | Feijao       | 1          | 8.00           | 8.00        |
| 103       | Oleo         | 3          | 5.00           | 15.00       |

## Questão 2: Produto mais vendido

**Objetivo:** Identificar o produto que possui a maior quantidade total de unidades compradas.

**Resultado Esperado:**

| ID_Produto | Nome_Produto | Quantidade_Total |
|:-----------|:-------------|:-----------------|
| 3          | Oleo         | 3                |

## Questão 3: Quantidade total comprada por produto

**Objetivo:** Listar todos os produtos e a quantidade total de unidades compradas de cada um, incluindo produtos que não tiveram compras registradas (neste caso, todos os produtos têm compras).

**Resultado Esperado:**

| ID_Produto | Nome_Produto | Quantidade_Total |
|:-----------|:-------------|:-----------------|
| 1          | Arroz        | 2                |
| 2          | Feijao       | 1                |
| 3          | Oleo         | 3                |
