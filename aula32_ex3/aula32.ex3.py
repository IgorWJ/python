"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 
"""

nome = input('Qual o seu nome? ')

if len(nome) >= 1:
    if len(nome) <= 4:
        print(f'Seu nome tem {len(nome)} letra(s) e é curto')
    elif len(nome) <= 6:
        print(f'Seu nome tem {len(nome)} letra(s) e é normal')
    else:
        print(f'Seu nome tem {len(nome)} letra(s) e é grande')
else:
    print('Digite pelo menos 1 letra')