n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

print("\nEscolha a operação:")
print("+  Soma")
print("-  Subtração")
print("*  Multiplicação")
print("/  Divisão")

op = input("Digite a operação: ")

operacoes = {
    "+": n1 + n2,
    "-": n1 - n2,
    "*": n1 * n2,
    "/": n1 / n2
}

print("Resultado:", operacoes[op])