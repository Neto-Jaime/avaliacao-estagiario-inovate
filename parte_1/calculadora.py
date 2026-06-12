class CalculadoraCompra:

    def calcular_total(self, produtos):
        total = 0

        for produto in produtos:
            total += produto.quantidade * produto.preco

        return total