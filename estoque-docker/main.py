from estoque import Estoque

estoque = Estoque()

while True:

    print("=" * 35)
    print("    SISTEMA DE ESTOQUE")
    print("=" * 35)
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto")
    print("4 - Atualizar quantidade")
    print("5 - Remover produto")
    print("6 - Valor total do estoque")
    print("0 - Sair")
    print("=" * 35)

    opcao = input("Escolha: ")

    if opcao == "1":
        estoque.cadastrar()

    elif opcao == "2":
        estoque.listar()

    elif opcao == "3":
        estoque.buscar()

    elif opcao == "4":
        estoque.atualizar()

    elif opcao == "5":
        estoque.remover()

    elif opcao == "6":
        estoque.total()

    elif opcao == "0":
        print("Encerrando...")
        break

    else:
        print("Opção inválida.")


#o main.py é o arquivo principal do programa.
#Ele funciona como o menu de entrada do sistema de estoque.
#importa a classe Estoque do arquivo/módulo estoque
#cria um objeto chamado estoque
#entra em um while True, ou seja, um laço infinito
#mostra um menu com opções
#lê a escolha do usuário
#chama o método correspondente da classe Estoque

# O WHILE TRUE é Esse laço que faz o programa continuar rodando até o usuário escolher sair. Ou seja, o menu vai aparecer repetidamente depois de cada ação.