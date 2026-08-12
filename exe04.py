def celsius_fahrenheit(valor_celsius):
    return((valor_celsius * 9) /5 ) + 32
def fahrenheit_celsius(valor_fahrenheit):
    return ((valor_fahrenheit * -32) * 5) / 9

def menu():
    print('Escolha uma opções: ')
    print('\t1- Celsius para fahrenheit')
    print('\t2- Fahrenheit para Celsius')
    opcao = input('Sua Escolha: ')

    valor = float('Informe sua Temperatura: ')

    if opcao == 1:
        print(f'Conversao: {celsius_fahrenheit(valor)}')
    elif opcao == 2:
        print(f'Conversao: {fahrenheit_celsius(valor)}')
    else:
        print('Valor Invalido')

menu()