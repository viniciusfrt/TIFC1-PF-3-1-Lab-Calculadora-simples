continuar = 's'

while continuar == 's':
    print("=== CALCULADORA ===")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    opcao = input("Escolha uma operação: ")
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))

    if opcao == "1":
        resultado = n1 + n2
        print(f"Resultado: {resultado}")
    elif opcao == "2":
        resultado = n1 - n2
        print(f"Resultado: {resultado}")
    elif opcao == "3":
        resultado = n1 * n2
        print(f"Resultado: {resultado}")
    elif opcao == "4":
        if n2 == 0:
            print("Não é possível dividir por zero.")
        else:
            resultado = n1 / n2
            print(f"Resultado: {resultado}")
    else:
        print("Operação inválida.")

    continuar = input("Deseja realizar outra operação? (s/n): ")

print("Calculadora encerrada.")