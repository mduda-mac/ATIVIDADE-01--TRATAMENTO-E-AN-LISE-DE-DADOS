casa = float(input('Digite o valor da casa: '))
salario = float(input('Digite o valor do salário: '))
pagar = int(input('Digite quantos anos vai pagar a casa: '))

meses = pagar * 12
parcela = casa / meses
limite = salario * 0.30

if parcela <= limite:
    print('APROVADO')
else:
    print('RECUSADO')

print('O valor da parcela é R$', parcela)