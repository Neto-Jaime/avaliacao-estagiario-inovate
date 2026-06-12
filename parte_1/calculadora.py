class CalculadoraCompra:
    
    def validar_produtos(self, produtos):
        for produto in produtos:

            if produto.quantidade <= 0:
                raise ValueError(f"Quantidade inválida para {produto.nome}")

            if produto.preco < 0:
                raise ValueError(f"Preço inválido para {produto.nome}")


    def calcular_total(self, produtos):
        """
        Calcula o valor total da compra.
        """
        self.validar_produtos(produtos)
        total = 0
        for produto in produtos:           
            total += produto.quantidade * produto.preco
        return total
    
    
    def aplicar_desconto(self, total):
        """
        Aplica 10% de desconto para compras acima de R$100.
        """
        if total > 100:
            return total * 0.10
        return 0
    
    
    def exibir_resumo(self, produtos):
        if not produtos:
            print("\n[AVISO] Nenhum produto na lista para exibir resumo.")
            return

        print("\n=== RESUMO DA COMPRA ===")

        for produto in produtos:
            subtotal_produto = (produto.quantidade * produto.preco)

            print(
                f"{produto.nome} | "
                f"Qtd: {produto.quantidade} | "
                f"Preço: R$ {produto.preco:.2f} | "
                f"Subtotal: R$ {subtotal_produto:.2f}")