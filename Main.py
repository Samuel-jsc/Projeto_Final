from modelos.clientes import Cliente
from modelos.usuario import Administrador
from modelos.produtos import Produto

cliente = Cliente('João', 'Torre 3', '12')
adm = Administrador('Samuel', 'Torre 5', '46', '1234')
estoque = []
# cadastrar produtos no estoque 


def mostrar_estoque():
    print("\n Estoque de produtos:")
    if not estoque:
        print("O estoque está vazio.")
    else: 
        for i, produto in enumerate(estoque, start=1):
            print(f"{i}. {produto.nome.ljust(20)} Preço: R${produto.preco:.2f} Quantidade: {produto.quantidade}")

# Menu principal
usuario_atual = None

while True:
    if usuario_atual is None:
        # Menu de login
        print('''===================== Login ====================
        1 - Entrar como Administrador
        2 - Entrar como Cliente
        0 - Sair
        ''')
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            senha = input("Digite a senha do administrador: ")
            if adm.autenticar(senha):
                usuario_atual = adm
                print(f"Bem-vindo, Administrador {adm.nome}!")
            else:
                print("Senha incorreta.")
        elif escolha == '2':
            usuario_atual = cliente
            print(f"Bem-vindo, Cliente {cliente.nome}!")
        elif escolha == '0':
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

    elif usuario_atual == adm:
        # Menu ADM
        print('''===== Menu ADM =====
        1 - Cadastrar produto
        2 - Remover produto
        3 - Mostrar estoque
        9 - Trocar usuário
        0 - Sair
        ''')
        opcao = input("Escolha uma opção: ")
        match opcao:
            case '1':
                nome = input("Nome do produto: ")
                preco = float(input("Preço: "))
                quantidade = int(input("Quantidade: "))
                estoque.append(adm.cadastrar_produto(nome, preco, quantidade))
                print(f"Produto {nome} cadastrado.")
            case '2':
                nome = input("Nome do produto a remover: ")
                adm.remover_produto(estoque, nome)
            case '3':
                mostrar_estoque()
            case '9':
                usuario_atual = None
            case '0':
                break

    elif usuario_atual == cliente:
        # Menu Cliente
        print('''===== Menu Cliente =====
        4 - Adicionar produto ao carrinho
        5 - Mostrar carrinho
        6 - Finalizar compra
        9 - Trocar usuário
        0 - Sair
        ''')
        opcao = input("Escolha uma opção: ")
        match opcao:
            case '4':
                mostrar_estoque()
                if estoque:
                    escolha = int(input("Número do produto: "))
                    if 1 <= escolha <= len(estoque):
                        cliente.adicionar_produto(estoque[escolha-1])
                        print(f"{estoque[escolha-1].nome} adicionado ao carrinho.")
            case '5':
                cliente.mostrar_carrinho()
            case '6':
                cliente.finalizar_compra()
            case '9':
                usuario_atual = None
            case '0':
                break
