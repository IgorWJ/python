""""
Iterando strings com while
"""

nome = input('Digite o seu nome: ')

indice = 0
nome_novo = ''

while indice < len(nome):
    nome_novo += f'*{nome[indice]}'
    indice += 1

print(nome_novo + '*')
    

