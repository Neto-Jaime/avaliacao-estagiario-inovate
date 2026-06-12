-- ==================================================
            --       QUESTÃO 1
            -- Valor total de cada compra
-- ==================================================

SELECT
    c.ID_Compra,
    p.Nome_Produto,
    c.Quantidade,
    p.Preco_Unitario,
    (c.Quantidade * p.Preco_Unitario) AS Valor_Total
FROM Compras c
INNER JOIN Produtos p
    ON c.ID_Produto = p.ID_Produto;


-- ==================================================
              --      QUESTÃO 2
                -- Produto mais vendido
-- ==================================================

SELECT
    p.ID_Produto,
    p.Nome_Produto,
    SUM(c.Quantidade) AS Quantidade_Total
FROM Produtos p
INNER JOIN Compras c
    ON p.ID_Produto = c.ID_Produto
GROUP BY
    p.ID_Produto,
    p.Nome_Produto
ORDER BY Quantidade_Total DESC
LIMIT 1;