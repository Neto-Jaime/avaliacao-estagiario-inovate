# Avaliação Técnica para Estagiário Backoffice INOVATE

Este repositório contém a solução desenvolvida como parte do processo de avaliação técnica para a vaga de Estagiário Backoffice INOVATE da Escola Bahiana de Medicina e Saúde Pública. O projeto aborda desafios de lógica de programação e manipulação de dados com SQL, demonstrando competências essenciais para a função.

## Objetivo

O propósito desta avaliação é demonstrar a capacidade como:
*   **Desenvolvimento e Manutenção de Software:** Implementar soluções funcionais e bem estruturadas.
*   **Depuração e Testes:** Garantir a correção e robustez do código através de validações.
*   **Documentação Técnica:** Produzir documentação clara e abrangente que facilite o entendimento e a manutenção do projeto.
*   **Qualidade de Código:** Adotar boas práticas de programação, convenções e nomenclatura.
*   **Organização e Comunicação:** Estruturar o projeto de forma lógica e comunicar as soluções de maneira eficaz.
*   **Aprendizado Contínuo:** Aplicar conceitos e técnicas relevantes para a resolução dos problemas propostos.

## Estrutura do Projeto

O repositório está organizado em duas partes principais, cada uma focada em um aspecto da avaliação:

```
avaliacao-estagiario-inovate/
├── .git/                     # Metadados do Git
├── parte_1/                  # Parte 1 - Lógica de Programação (Python)
│   ├── calculadora.py        # Classe para cálculo de compras e aplicação de descontos
│   ├── main.py               # Ponto de entrada da aplicação Python
│   └── produto.py            # Classe para representar um produto
├── parte_2/                  # Parte 2 - Consultas SQL
│   ├── consultas.sql         # Consultas SQL para análise de dados
│   ├── resultados_esperados.md # Documento com os resultados esperados das consultas SQL
│   └── schema.sql            # Definição do esquema do banco de dados e dados de exemplo
└── README.md                 # Documento principal do projeto
```

## Tecnologias Utilizadas

As seguintes tecnologias foram empregadas na construção desta solução:

*   **Python 3:** Linguagem de programação utilizada para a parte de lógica de programação.
*   **SQL (SQLite/Padrão ANSI):** Linguagem para manipulação e consulta de banco de dados, aplicada na parte de análise de dados.

## Parte 1 – Lógica de Programação (Python)

### Objetivo da Atividade

Desenvolver um sistema em Python para calcular o valor total de compras em um supermercado, aplicando regras de validação e um diferencial de desconto.

### Estratégia Adotada

A solução foi estruturada em classes para promover a modularidade e a reutilização de código:

*   `Produto`: Representa um item com nome, quantidade e preço unitário.
*   `CalculadoraCompra`: Contém a lógica para calcular o total da compra, aplicar descontos e exibir um resumo detalhado.

### Estrutura das Classes

#### `Produto`

```python
class Produto:
    def __init__(self, nome, quantidade, preco):
        self.nome = nome
        self.quantidade = quantidade
        self.preco = preco
```

Esta classe é um simples *data class* que armazena as informações básicas de um produto.

#### `CalculadoraCompra`

```python
class CalculadoraCompra:
    def calcular_total(self, produtos):
        # ... lógica de cálculo e validação ...

    def aplicar_desconto(self, total):
        # ... lógica de desconto ...

    def exibir_resumo(self, produtos):
        # ... lógica de exibição ...
```

Esta classe encapsula as operações de negócio relacionadas ao cálculo e resumo da compra.

### Validações Implementadas

Foram implementadas validações para garantir a integridade dos dados:

*   **Quantidade:** A quantidade de um produto deve ser maior que zero. Caso contrário, um `ValueError` é levantado.
*   **Preço:** O preço unitário de um produto não pode ser negativo. Caso contrário, um `ValueError` é levantado.

### Regra de Desconto

Um desconto de 10% é aplicado ao valor total da compra se o subtotal for superior a R$ 100,00. O método `aplicar_desconto` retorna o valor do desconto a ser subtraído do total.

### Tratamento de Erros

O método `calcular_total` levanta `ValueError` para quantidades ou preços inválidos, permitindo que a aplicação que o utiliza trate essas exceções de forma adequada.

### Boas Práticas Utilizadas

*   **Orientação a Objetos:** Utilização de classes para modelar entidades e comportamentos, promovendo a organização do código.
*   **Modularidade:** Separação de responsabilidades em arquivos distintos (`produto.py`, `calculadora.py`, `main.py`).
*   **Clareza:** Nomes de variáveis e métodos descritivos, facilitando a leitura e compreensão do código.
*   **Validação de Entrada:** Verificação de dados de entrada para prevenir cálculos incorretos e garantir a robustez da aplicação.

### Fluxo de Funcionamento

O script `main.py` orquestra o fluxo da aplicação:

1.  Define uma lista de objetos `Produto` com dados de exemplo.
2.  Instancia a `CalculadoraCompra`.
3.  Chama `exibir_resumo` para mostrar os detalhes de cada produto e seus subtotais.
4.  Calcula o subtotal da compra utilizando `calcular_total`.
5.  Aplica o desconto, se elegível, com `aplicar_desconto`.
6.  Calcula o total final da compra.
7.  Imprime o subtotal, o desconto aplicado e o total final.

### Exemplo de Entrada

Os produtos de exemplo utilizados no `main.py` são:

```python
produtos = [
    Produto("Arroz", 2, 15),
    Produto("Feijão", 1, 8),
    Produto("Óleo", 3, 5)
]
```

### Exemplo de Saída

Ao executar `main.py`, a saída esperada é:

```
=== RESUMO DA COMPRA ===
Arroz | Qtd: 2 | Preço: R$ 15.00 | Subtotal: R$ 30.00
Feijão | Qtd: 1 | Preço: R$ 8.00 | Subtotal: R$ 8.00
Óleo | Qtd: 3 | Preço: R$ 5.00 | Subtotal: R$ 15.00
Subtotal: R$ 53.00
Desconto: R$ 0.00
Total Final: R$ 53.00
```

## Parte 2 – SQL

### Objetivo

Demonstrar proficiência em SQL através da criação de um esquema de banco de dados e da elaboração de consultas para extrair informações específicas sobre produtos e compras.

### Estrutura das Consultas

O arquivo `consultas.sql` contém três questões, cada uma com uma consulta SQL correspondente:

1.  **Valor total de cada compra:** Calcula o valor total de cada item em uma compra, unindo as tabelas `Compras` e `Produtos`.
2.  **Produto mais vendido:** Identifica o produto com a maior quantidade total vendida, utilizando agregação e ordenação.
3.  **Quantidade total comprada por produto:** Lista todos os produtos e a quantidade total de unidades compradas, incluindo produtos sem vendas, através de um `LEFT JOIN`.

### Conceitos SQL Aplicados

*   **DDL (Data Definition Language):** Criação de tabelas (`CREATE TABLE`) com chaves primárias (`PRIMARY KEY`) e chaves estrangeiras (`FOREIGN KEY`).
*   **DML (Data Manipulation Language):** Inserção de dados (`INSERT INTO`).
*   **DQL (Data Query Language):** Seleção de dados (`SELECT`) com:
    *   **Junções (`JOIN`):** `INNER JOIN` para combinar registros de tabelas relacionadas e `LEFT JOIN` para incluir todos os registros de uma tabela, mesmo que não haja correspondência na outra.
    *   **Filtros (`WHERE`):** Embora não explicitamente usados nas consultas fornecidas, o conceito é fundamental para refinar resultados.
    *   **Ordenações (`ORDER BY`):** Para apresentar os resultados em uma sequência lógica.
    *   **Agregações (`SUM`, `GROUP BY`):** Para realizar cálculos sobre conjuntos de linhas e agrupar resultados.
    *   **Funções:** `COALESCE` para tratar valores `NULL` em agregações.
    *   **Limitação (`LIMIT`):** Para restringir o número de registros retornados.

### Resultados Esperados

Os resultados esperados para cada consulta SQL estão detalhados no arquivo `parte_2/RESULTADOS_ESPERADOS.md`.

## Boas Práticas Adotadas

*   **Separação de Responsabilidades:** O projeto está dividido em módulos lógicos (Python e SQL).
*   **Legibilidade:** Código Python e consultas SQL formatados e com nomes descritivos.
*   **Organização:** Estrutura de diretórios clara e intuitiva.
*   **Documentação:** READMEs explicativos e comentários relevantes no código.
*   **Versionamento:** Utilização de Git para controle de versão, evidenciado pelo histórico de commits.

## Testes e Validação

### Parte 1 (Python)

A solução Python foi validada através da execução do `main.py` e de testes manuais para as regras de validação de quantidade e preço, bem como para a regra de desconto. Os `ValueError` são levantados conforme esperado para entradas inválidas, e o desconto é aplicado corretamente para subtotais acima de R$ 100,00.

### Parte 2 (SQL)

As consultas SQL foram validadas executando-as contra o esquema e os dados de exemplo fornecidos em `schema.sql`. Os resultados obtidos correspondem aos resultados esperados, conforme documentado em `parte_2/RESULTADOS_ESPERADOS.md`.

## Como Executar

### Parte 1 (Python)

1.  Navegue até o diretório `parte_1`:
    ```bash
    cd parte_1
    ```
2.  Execute o script `main.py`:
    ```bash
    python3 main.py
    ```

### Parte 2 (SQL)

Para executar as consultas SQL, você precisará de um cliente SQL (como `sqlite3`, `MySQL Workbench`, `DBeaver`, etc.) ou de uma ferramenta de linha de comando que suporte SQL.

1.  Crie o banco de dados e as tabelas, inserindo os dados de exemplo, executando o conteúdo de `schema.sql`.
2.  Execute as consultas contidas em `consultas.sql` no seu ambiente SQL.

## Possíveis Melhorias Futuras

Para aprimorar ainda mais este projeto, as seguintes melhorias podem ser consideradas:

*   **Parte 1 (Python):**
    *   **Testes Unitários:** Implementar um *framework* de testes como por exemplo o (`unittest` ou `pytest`) para as classes `Produto` e `CalculadoraCompra`, garantindo a cobertura e a robustez do código.
    *   **Tratamento de Descontos Flexível:** Permitir a configuração de múltiplas regras de desconto (por produto, por categoria, por valor total, etc.) e a aplicação de cupons.
    *   **Gerenciamento de Estoque:** Adicionar funcionalidades para controlar o estoque dos produtos.

*   **Parte 2 (SQL):**
    *   **Otimização de Consultas:** Para grandes volumes de dados, analisar e otimizar o desempenho das consultas SQL, utilizando índices e outras técnicas.
    *   **Normalização:** Avaliar a normalização do esquema do banco de dados para garantir a integridade e reduzir a redundância de dados em cenários mais complexos.

## Autor

Jaime Neto <jaimereis637@gmail.com>
