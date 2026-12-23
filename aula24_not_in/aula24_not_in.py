# Operadores in e not in
# Stings são iteráveis
# 0 1 2 3 4 5
# I g o r
# -6-5-4-3-2-1


nome = input('Digite o seu nome: ')
encontrar = input('Digite o que deseja encontrar: ')

if encontrar in nome:
    print(f'{encontrar} está em {nome}')
else: 
    print(f'{encontrar} não está em {nome}')