from produto import Produto
from calculadora import CalculadoraCompra

produtos = [
    Produto("Arroz", 2, 15),
    Produto("Feijão", 1, 8),
    Produto("Óleo", 3, 5)
]

calculadora = CalculadoraCompra()

try:
    subtotal = calculadora.calcular_total(produtos)
    desconto = calculadora.aplicar_desconto(subtotal)
    total_final = subtotal - desconto

    calculadora.exibir_resumo(produtos)

    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total Final: R$ {total_final:.2f}")
except ValueError as e:
    print(f"\n[ERRO] Falha no processamento da compra: {e}")
except Exception as e:
    print(f"\n[ERRO INESPERADO] Ocorreu um problema: {e}")