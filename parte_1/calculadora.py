class CalculadoraCompra:

    def calcular_total(self, produtos):
        total = 0

        for produto in produtos:
            if produto.quantidade <= 0:
                raise ValueError(f"Quantidade inválida para {produto.nome}")
            if produto.preco < 0:
                raise ValueError(f"Preço inválido para {produto.nome}")
            
            total += produto.quantidade * produto.preco

        return total