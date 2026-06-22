class Produto:
    def __init__(self, nome, preco,quantidade=1):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade


    def mostrar_dados(self):
        print(f"Produto: {self.nome.ljust(20)} Preço: R${self.preco:.2f}")
