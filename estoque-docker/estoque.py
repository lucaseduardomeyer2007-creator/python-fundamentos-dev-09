import json

from produto import Produto

class Estoque:

    def __init__(self):
        self.arquivo = "produtos.json"


    def carregar(self):
        try:
            with open(self.arquivo, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except:
            return []


    def salvar(self, produtos):
        with open(self.arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(produtos, arquivo, indent=4, ensure_ascii=False)
            # Aqui acontece a gravação no JSON, indent serve para deixar o JSON mais bonito
            # O ensure serve para permitir acentos normalmente.
            #json.dump() É uma função da biblioteca json que converte um objeto Python em JSON e grava diretamente em um arquivo.

            
    def cadastrar(self):

        produtos = self.carregar()

        codigo = int(input("Código: "))
        nome = input("Nome: ")
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço: "))

        produto = Produto(codigo, nome, quantidade, preco)

        produtos.append(produto.to_dict())

        self.salvar(produtos)

        print("\nProduto cadastrado com sucesso!\n")


    def listar(self):

        produtos = self.carregar()

        if len(produtos) == 0:
            print("\nNenhum produto cadastrado.\n")
            return
          #LEN significa length,a quantida de dos produtos  
        print("\n" + "=" * 70)
        print(f"{'CÓDIGO':<10}{'NOME':<25}{'QUANTIDADE':<15}{'PREÇO':>15}")
        print("=" * 70)

        for produto in produtos:
            print(
                f"{produto['codigo']:<10}"
                f"{produto['nome']:<25}"
                f"{produto['quantidade']:<15}"
                f"R$ {produto['preco']:>9.2f}"
            )

    print("=" * 70)

        #Os números representam a largura da coluna:
        #<10 → ocupa 10 caracteres, alinhado à esquerda.
        #<25 → ocupa 25 caracteres.
        #<15 → ocupa 15 caracteres.
        #>15 → ocupa 15 caracteres, alinhado à direita.

    def buscar(self):

        codigo = int(input("Digite o código: "))

        produtos = self.carregar()

        for produto in produtos:

            if produto["codigo"] == codigo:

                print("\nProduto encontrado!\n")

                print(produto)

                return

        print("Produto não encontrado.")


    def atualizar(self):

        codigo = int(input("Código do produto: "))

        produtos = self.carregar()

        for produto in produtos:

            if produto["codigo"] == codigo:

                nova = int(input("Nova quantidade: "))

                produto["quantidade"] = nova

                self.salvar(produtos)

                print("Quantidade atualizada!")

                return

        print("Produto não encontrado.")


    def remover(self):

        codigo = int(input("Código do produto: "))

        produtos = self.carregar()

        for produto in produtos:

            if produto["codigo"] == codigo:

                produtos.remove(produto)

                self.salvar(produtos)

                print("Produto removido!")

                return

        print("Produto não encontrado.")


    def total(self):

        produtos = self.carregar()

        soma = 0

        for produto in produtos:

            soma += produto["quantidade"] * produto["preco"]

        print(f"\nValor total do estoque: R$ {soma:.2f}\n")