# Relatório de Testes e Validação

Este documento detalha os procedimentos de teste realizados para garantir que a solução atenda a todos os requisitos técnicos e de negócio especificados na avaliação.

## Parte 1: Lógica de Programação (Python)

Foram executados testes de estresse para validar a robustez do sistema frente a entradas diversas.

| Cenário de Teste | Entrada | Resultado Esperado | Status |
|:-----------------|:--------|:-------------------|:-------|
| **Caso Normal** | Lista padrão do PDF | Cálculo correto (R$ 53.00) | ✅ Passou |
| **Quantidade Zero** | Qtd: 0 | Lançar `ValueError` | ✅ Passou |
| **Quantidade Negativa** | Qtd: -1 | Lançar `ValueError` | ✅ Passou |
| **Preço Negativo** | Preço: -5.00 | Lançar `ValueError` | ✅ Passou |
| **Desconto (> 100)** | Total: 1200.00 | Aplicar 10% de desconto | ✅ Passou |
| **Limite Desconto** | Total: 100.00 | Sem desconto (regra > 100) | ✅ Passou |
| **Lista Vazia** | `[]` | Total 0.00 sem erros | ✅ Passou |

### Tratamento de Exceções
O sistema foi atualizado para capturar erros de validação no `main.py`, exibindo mensagens amigáveis ao usuário em vez de encerrar com um erro de sistema (*crash*).

## Parte 2: SQL

As consultas foram validadas em ambiente SQLite, garantindo que a lógica de junções e agregações esteja correta.

| Questão | Conceito Validado | Observação | Status |
|:--------|:------------------|:-----------|:-------|
| **Questão 1** | `INNER JOIN` e Cálculo | Valor total por item calculado corretamente | ✅ Passou |
| **Questão 2** | `GROUP BY` e `LIMIT` | Identificou o produto "Óleo" como mais vendido | ✅ Passou |
| **Questão 3** | `LEFT JOIN` e `COALESCE` | Garante exibição de produtos mesmo sem vendas | ✅ Passou |

## Conclusão

A solução demonstra alta confiabilidade, tratando casos de erro de forma proativa e garantindo a integridade dos cálculos financeiros e das consultas de dados.
