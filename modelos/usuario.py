from modelos.produtos import Produto

class Usuario:
    def __init__(self, nome, bloco, apto):
        self.nome = nome
        self.bloco = bloco
        self.apto = apto


# classe adm que herda da classe usuario, cadastrar e remover o produto 
class Administrador(Usuario):
    def __init__(self, nome, bloco, apto, senha):
        super().__init__(nome, bloco, apto)
        self._senha = senha 

    def autenticar(self, senha):
        return self._senha == senha    

    def cadastrar_produto(self, nome_produto, preco_produto,quantidade=1):
        produto = Produto(nome_produto, preco_produto,quantidade)     
        return produto
    
    #mostrar o nome e onde mora do usuario
    def mostrar_dados(self):
        print(f"Nome: {self.nome.ljust(20)}")
        print(f"Bloco: {self.bloco.ljust(20)}")
        print(f"Apto: {self.apto.ljust(20)}")
    
    # localiza o produto na lista e se ele existir remove o produto da lista, caso contrario ele informa que nao existe
    def remover_produto(self, estoque, nome_produto):
        for produto in estoque:
            if produto.nome.lower() == nome_produto.lower():
                estoque.remove(produto)
                print(f"Produto {nome_produto} removido com sucesso.")
                return 
        print(f"Produto {nome_produto} não encontrado no estoque. ")

    
    