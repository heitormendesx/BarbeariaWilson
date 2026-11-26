for i in range(3):
    entrada = input('Número: ')

    if entrada.isnumeric():
        num1=entrada
        break

    print('\nTente novamente!')

print(f'\n\nNúmero: {num1}')


