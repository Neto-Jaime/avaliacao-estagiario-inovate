from produto import Produto
from calculadora import CalculadoraCompra

produtos = [
    Produto("Arroz", 2, 15),
    Produto("Feijão", 1, 8),
    Produto("Óleo", 3, 5)
]

calculadora = CalculadoraCompra()

calculadora.exibir_resumo(produtos)

subtotal = calculadora.calcular_total(produtos)
desconto = calculadora.aplicar_desconto(subtotal)
total_final = subtotal - desconto

print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Total Final: R$ {total_final:.2f}")