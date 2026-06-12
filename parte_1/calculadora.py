class CalculadoraCompra:
    """
    Calcula o valor total da compra.
    """
    def calcular_total(self, produtos):
        total = 0

        for produto in produtos:
            if produto.quantidade <= 0:
                raise ValueError(f"Quantidade inválida para {produto.nome}")
            if produto.preco < 0:
                raise ValueError(f"Preço inválido para {produto.nome}")
            
            total += produto.quantidade * produto.preco

        return total
    
    
    def aplicar_desconto(self, total):
        """
        Aplica 10% de desconto para compras acima de R$100.
        """
        if total > 100:
            return total * 0.10
        return 0