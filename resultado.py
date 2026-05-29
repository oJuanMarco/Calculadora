def result(operador,num1,num2):
    try:
        while True:
            match operador:
                case "+":
                    return num1+num2
                case "-":
                    return num1-num2
                case "*":
                    return num1*num2
                case "/":
                    return num1/num2
                case _:
                    print("Opção inválida\n")
                    operador = input("Escolha a operação (+,-,* ou /): ")
    except ZeroDivisionError:
        return "Erro: Divisão por zero não é permitida."