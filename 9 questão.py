#Quantidade de Km rodados pelo carro alugado
Km_rodados = float(input("Digite a quantidade de Km rodados: ")) 
#Quantidade de dias que o carro foi alugado
Dias_alugados = int(input("Digite a quantidade de dias que o carro foi alugado: "))
#cada dia custa R$ 60,00 e cada Km custa R$ 0,15
Valor_total = (Dias_alugados * 60) + (Km_rodados * 0.15)
print(f"O valor total a ser pago é: R$ {Valor_total:.2f}")