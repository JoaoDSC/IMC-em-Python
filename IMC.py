import math
def imcs(peso,altura):
    imc = peso / math.pow(altura, 2)
    
    print(f'\nSeu IMC é {imc:.1f}\n')

    if imc < 18.5:
        print('Você está Abaixo do Peso\n')
    elif 18.5 <= imc < 25:
        print('Você está com o Peso Normal\n')
    elif 25 <= imc < 30:
        print('Você está no Quadro de Sobrepeso\n')
    else:
        print('Você está no Quadro de Obesidade\n') 
    return imc

print('=====SAIBA SEU IMC=====\n')  
peso = float(input('Digite seu Peso: '))
altura = float(input('Digite sua Altura: '))

(imcs(peso,altura)) 
