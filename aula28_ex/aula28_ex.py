""""
Exercício:
1 - Peça ao usuário para digitar seu nome
2 - Peça ao usuário para digitar sua idade
3 - Se nome e idade forem digitados:
    Exiba:
        Seu nome é {nome}
        Seu nome invertido é {nome invertido}
        Seu nome contém (ou não) espaços
        Seu nome tem {n} Letras
        A primeira letra do seu nome é {letra}
        A última letra do seu nome é {letra}
Se nada for digitado em nome ou idade:
    exiba "Desculpe, você deixou campos vazios."
"""

name = input('Digite o seu nome: ')
age = input('Digite sua idade: ')

if name and age:
    print(f'Seu nome é: {name}')
    print(f'Seu nome invertido é: {name[::-1]}')
    if " " in name:
        print(f"Seu nome contém espaços")
    else: print(f'Seu nome não contém espaços')
    print(f'Seu nome tem {len(name)} letras')
    print(f'A primeira letra do seu nome é {name[0]}')
    print(f'A última letra do seu nome é: {name[-1]}')
else:
    print("Desculpe, você deixou campos vazios.")