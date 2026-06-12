from produto import Produto
from calculadora import CalculadoraCompra

produtos = [
    Produto("Arroz", 2, 15),
    Produto("Feijão", 1, 8),
    Produto("Óleo", 3, 5)
]

calculadora = CalculadoraCompra()

total = calculadora.calcular_total(produtos)
print(f"Valor total da compra: R$ {total:.2f}")