""""
Repetições
while (enquanto)
Executa uma ação enquanto uma condição for verdadeira
Loop infinito -> Quando uma código não tem fim
"""

cont = 0

while cont < 10:
    cont+= 1
    if cont == 4:
        continue
    print(cont)

print('Acabou')

