#programa que calcula o tempo de uma viagem de carro, dado a distância e a velocidade média
distancia = float(input("Digite a distância da viagem em km: "))
velocidade_media = float(input("Digite a velocidade média em km/h: "))
tempo = distancia / velocidade_media
print(f"O tempo da viagem é de {tempo:.2f} horas.")