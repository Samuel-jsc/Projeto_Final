
from modelos.produtos import Produto
from modelos.usuario import Usuario

class Cliente(Usuario):
    def __init__(self,nome, bloco, apto):
        super().__init__(nome, bloco, apto)
        self.carrinho = []


    def adicionar_produto(self, produto):
    # cria uma cópia independente do produto
        for item in self.carrinho:
            if item.nome.lower() == produto.nome.lower():
                item.quantidade += 1
            return
    # se não existe, adiciona uma cópia com quantidade = 1
        copia = Produto(produto.nome, produto.preco, 1)
        self.carrinho.append(copia)

    def mostrar_carrinho(self):
        print("Carrinho de compras:")
        if not self.carrinho:
             print("Carrinho vazio.")
        else:
            for produto in self.carrinho:
             subtotal = produto.preco * produto.quantidade
            print(
            f"{produto.nome.ljust(20).upper()}\n "
            f"Quantidade: {produto.quantidade}\n "
            f"Preço: R${produto.preco:.2f}\n "
            f"Subtotal: R${subtotal:.2f}\n "
)
        

        for produto in self.carrinho:
            print(f"Produto: {produto.nome.ljust(20)} Preço: R${produto.preco:.2f}")
    
    def remover_produto(self, nome_produto):
        for produto in self.carrinho:
            if produto.nome.lower() == nome_produto.lower():
                self.carrinho.remove(produto)
                print(f"Produto {nome_produto} removido com sucesso do carrinho.")
                return 
        print(f"Produto {nome_produto} não encontrado no carrinho. ")
    
    def finalizar_compra(self):
        if not self.carrinho:
            print("O carrinho está vazio.")
            return 
        total = sum(produto.preco * produto.quantidade for produto in self.carrinho)
        print('Resumo da compra:')
        for produto in self.carrinho:
            print(f"{produto.nome.ljust(20)} x {produto.quantidade} = R${produto.preco * produto.quantidade:.2f} ")
                  
        print(f"Total da compra: R${total:.2f}")
        self.carrinho.clear()