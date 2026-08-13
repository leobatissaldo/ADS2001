import calculadora

opcao = int(input("Digite sua opção: "))
num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))

def menu():
    match opcao:
        case 1:
            print(calculadora.somar(a, b))
        case 2:
            print(calculadora.subtrair(a, b))
        case 3:
            print(multiplicar(a, b))
        case 4:
            print(dividir(a, b))
        case 0:
            print("acabou")

menu()