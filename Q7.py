carro=int(input('Digite a velocidade do carro:'))
if carro >=80:
    multa=(carro-80)*5
    print('MULTADO')
    print('Valor da multa é R$',multa)
else:
    print('Velocidade dentro do limite')