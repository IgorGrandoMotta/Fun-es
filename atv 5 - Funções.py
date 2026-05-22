def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro: divisão por zero!"
    return a / b

def exibir_menu():
    print("\n===== CALCULADORA =====")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("0. Sair")
    print("=======================")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("Saindo da calculadora. Até logo!")
            break
        elif opcao in ("1", "2", "3", "4"):
            a = float(input("Digite o primeiro valor: "))
            b = float(input("Digite o segundo valor: "))

            if opcao == "1":
                print(f"Resultado: {soma(a, b)}")
            elif opcao == "2":
                print(f"Resultado: {subtracao(a, b)}")
            elif opcao == "3":
                print(f"Resultado: {multiplicacao(a, b)}")
            elif opcao == "4":
                print(f"Resultado: {divisao(a, b)}")
        else:
            print("Opção inválida! Tente novamente.")

main()