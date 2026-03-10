salario=int(input("Digite o valor do salário: "))
aumento=float(input("digite a porcentagem de aumento: "))
salario_aumentado=salario+(salario*aumento/100)
print(f"O valor do salário com aumento é:R$ {salario_aumentado:.2f}")