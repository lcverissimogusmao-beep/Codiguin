preço_mercadoria = float(input("Digite o preço da mercadoria: "))
desconto = float(input("Digite o percentual de desconto: "))
preço_com_desconto = preço_mercadoria - (preço_mercadoria * desconto / 100  )
print(f"O preço da mercadoria com desconto é: R$ {preço_com_desconto:.2f}")