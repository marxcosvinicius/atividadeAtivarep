"""
Sistema de Gerenciamento - Coffee Shops Tia Rosa
Aluno: João da Silva
Data: 08/08/2025

Objetivo:
Criar um sistema simples para gerenciar produtos, clientes e pedidos
de uma cafeteria fictícia, aplicando conceitos básicos de lógica de programação.
"""

# Listas para armazenar os dados
produtos = []   # Ex.: {"nome": "Café Expresso", "preco": 5.0}
clientes = []   # Ex.: {"nome": "Maria", "telefone": "9999-9999"}
pedidos = []    # Ex.: {"cliente": "Maria", "total": 15.0}

# Função para cadastrar produto
def cadastrar_produto():
    print("\n--- Cadastro de Produto ---")
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto (R$): "))
    produto = {"nome": nome, "preco": preco}
    produtos.append(produto)
    print("Produto cadastrado com sucesso!")

# Função para listar produtos
def listar_produtos():
    print("\n--- Lista de Produtos ---")
    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
    else:
        for i, p in enumerate(produtos):
            print(f"{i+1}. {p['nome']} - R$ {p['preco']:.2f}")

# Função para cadastrar cliente
def cadastrar_cliente():
    print("\n--- Cadastro de Cliente ---")
    nome = input("Nome do cliente: ")
    telefone = input("Telefone: ")
    cliente = {"nome": nome, "telefone": telefone}
    clientes.append(cliente)
    print("Cliente cadastrado com sucesso!")

# Função para listar clientes
def listar_clientes():
    print("\n--- Lista de Clientes ---")
    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
    else:
        for i, c in enumerate(clientes):
            print(f"{i+1}. {c['nome']} - Tel: {c['telefone']}")

# Função para registrar pedido
def registrar_pedido():
    print("\n--- Registrar Pedido ---")
    if len(clientes) == 0 or len(produtos) == 0:
        print("Cadastre pelo menos um cliente e um produto antes de registrar pedidos.")
        return
    
    listar_clientes()
    indice_cliente = int(input("Escolha o cliente pelo número: ")) - 1
    cliente = clientes[indice_cliente]
    
    total = 0
    while True:
        listar_produtos()
        indice_produto = int(input("Escolha o produto pelo número (0 para finalizar): "))
        if indice_produto == 0:
            break
        quantidade = int(input("Quantidade: "))
        produto = produtos[indice_produto - 1]
        total += produto["preco"] * quantidade
    
    pedido = {"cliente": cliente["nome"], "total": total}
    pedidos.append(pedido)
    print(f"Pedido registrado! Total: R$ {total:.2f}")

# Função para listar pedidos
def listar_pedidos():
    print("\n--- Lista de Pedidos ---")
    if len(pedidos) == 0:
        print("Nenhum pedido registrado.")
    else:
        for i, p in enumerate(pedidos):
            print(f"{i+1}. Cliente: {p['cliente']} - Total: R$ {p['total']:.2f}")

# Menu principal
def menu():
    while True:
        print("\n=== Sistema Coffee Shops Tia Rosa ===")
        print("1. Cadastrar Produto")
        print("2. Listar Produtos")
        print("3. Cadastrar Cliente")
        print("4. Listar Clientes")
        print("5. Registrar Pedido")
        print("6. Listar Pedidos")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            cadastrar_cliente()
        elif opcao == "4":
            listar_clientes()
        elif opcao == "5":
            registrar_pedido()
        elif opcao == "6":
            listar_pedidos()
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida.")

# Execução
menu()
