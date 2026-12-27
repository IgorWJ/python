""""
Repetições  
while (enquanto)
Executa uma ação equanto uma condição for vredadeira 
"""

condicao = True

while condicao:
    nome = input('Qual o seu nome? ')
    print(f'Olá, {nome}')

    if nome == 'sair':
        break
    
print("Acabou")