duplo_fatorial = int(input('Digite o valor da operação: '))

res=1

for i in range(duplo_fatorial, 0, -2):
    res  *= i
    print(f'i={i}')
    print(f'res={res}\n\n')

print(res)