-- ==================================================
-- QUESTÃO 1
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