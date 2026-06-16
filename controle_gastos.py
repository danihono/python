from tabulate import tabulate


# Classe que representa um gasto (o "molde")
class Gasto:
    def __init__(self, descricao, valor, categoria):
        self.descricao = descricao
        self.valor = valor
        self.categoria = categoria

    def mostrar(self):
        return f"{self.descricao} - R$ {self.valor:.2f} ({self.categoria})"


# Lista que guarda todos os gastos cadastrados
gastos = []

# Tupla com as categorias fixas do programa
categorias = ("Alimentacao", "Transporte", "Lazer", "Contas", "Outros")


def mostrar_menu():
    print("\n===== CONTROLE DE GASTOS =====")
    print("1 - Adicionar gasto")
    print("2 - Listar gastos")
    print("3 - Total por categoria")
    print("4 - Maior gasto")
    print("5 - Categorias usadas")
    print("0 - Sair")


def adicionar_gasto():
    descricao = input("Descricao do gasto: ")

    try:
        valor = float(input("Valor (R$): "))
    except ValueError:
        print("Valor invalido! Tente de novo usando numeros.")
        return

    print("Categorias disponiveis:")
    for i in range(len(categorias)):
        print(f"  {i + 1} - {categorias[i]}")

    escolha = input("Escolha o numero da categoria: ")
    if escolha.isdigit() and 1 <= int(escolha) <= len(categorias):
        categoria = categorias[int(escolha) - 1]
    else:
        print("Categoria invalida, usando 'Outros'.")
        categoria = "Outros"

    novo_gasto = Gasto(descricao, valor, categoria)
    gastos.append(novo_gasto)
    print("Gasto adicionado com sucesso!")


def listar_gastos():
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado ainda.")
        return

    tabela = []
    total = 0
    for g in gastos:
        tabela.append([g.descricao, f"R$ {g.valor:.2f}", g.categoria])
        total += g.valor

    print(tabulate(tabela, headers=["Descricao", "Valor", "Categoria"], tablefmt="grid"))
    print(f"Total gasto: R$ {total:.2f}")


def total_por_categoria():
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado ainda.")
        return

    totais = {}
    for g in gastos:
        if g.categoria in totais:
            totais[g.categoria] += g.valor
        else:
            totais[g.categoria] = g.valor

    tabela = []
    for categoria, valor in totais.items():
        tabela.append([categoria, f"R$ {valor:.2f}"])

    print(tabulate(tabela, headers=["Categoria", "Total"], tablefmt="grid"))


def maior_gasto():
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado ainda.")
        return

    maior = gastos[0]
    for g in gastos:
        if g.valor > maior.valor:
            maior = g

    print("Maior gasto registrado:")
    print(maior.mostrar())


def categorias_usadas():
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado ainda.")
        return

    usadas = set()
    for g in gastos:
        usadas.add(g.categoria)

    print("Categorias que voce ja usou:")
    for c in usadas:
        print(f" - {c}")


def main():
    rodando = True
    while rodando:
        mostrar_menu()
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            adicionar_gasto()
        elif opcao == "2":
            listar_gastos()
        elif opcao == "3":
            total_por_categoria()
        elif opcao == "4":
            maior_gasto()
        elif opcao == "5":
            categorias_usadas()
        elif opcao == "0":
            print("Saindo... ate logo!")
            rodando = False
        else:
            print("Opcao invalida, tente novamente.")


if __name__ == "__main__":
    main()
