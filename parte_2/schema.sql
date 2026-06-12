-- Criação da tabela deprodu produtos

CREATE TABLE Produtos (
    ID_Produto INTEGER PRIMARY KEY,
    Nome_Produto VARCHAR(100),
    Preco_Unitario DECIMAL(10,2)
);

-- Criação da tabela de compras

CREATE TABLE Compras (
    ID_Compra INTEGER PRIMARY KEY,
    ID_Produto INTEGER,
    Quantidade INTEGER,
    FOREIGN KEY (ID_Produto)
        REFERENCES Produtos(ID_Produto)
);

-- Inserido os produto

INSERT INTO Produtos VALUES
(1, 'Arroz', 15.00),
(2, 'Feijao', 8.00),
(3, 'Oleo', 5.00);

-- Inserido das compras

INSERT INTO Compras VALUES
(101, 1, 2),
(102, 2, 1),
(103, 3, 3);