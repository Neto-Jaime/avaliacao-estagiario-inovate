-- Criação da tabela de produtos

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