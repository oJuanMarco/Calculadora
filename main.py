from resultado import result

def calculadora():
    while True:
        try:
            numero1 = float(input("Digite o primeiro número: "))
            operacao = input("Escolha a operação: ")
            numero2 = float(input("Digite o segundo número: "))

            resultado = result(operacao,numero1,numero2)

            print(f"\nResultado: {resultado:.1f}")
            break
        except ValueError:
            print("Erro: Entrada inválida. Digite apenas números.")
if __name__=="__main__":
    calculadora()