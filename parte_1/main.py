from produto import Produto
from calculadora import CalculadoraCompra

produtos = [
    Produto("Arroz", -2, -2),
    Produto("Feijão", 00, 00),
    Produto("Óleo", 00, 00)
]

calculadora = CalculadoraCompra()

try:
    calculadora.exibir_resumo(produtos)
    subtotal = calculadora.calcular_total(produtos)
    desconto = calculadora.aplicar_desconto(subtotal)
    total_final = subtotal - desconto


    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total Final: R$ {total_final:.2f}")
except ValueError as e:
    print(f"\n[ERRO] Falha no processamento da compra: {e}")
except Exception as e:
    print(f"\n[ERRO INESPERADO] Ocorreu um problema: {e}")