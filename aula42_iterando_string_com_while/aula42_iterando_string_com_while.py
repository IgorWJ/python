frase = 'O Python é uma linguagem de programação '\
        'multiparadigma. '\
        'Python foi criado por Guido Van Rossum.'

i = 0
qtd_mais = 0
letra_mais = ''
while i < len(frase):

    if frase[i] == ' ':
        i += 1
        continue

    qtd_letras = frase.count(frase[i])

    if qtd_mais < qtd_letras:
        qtd_mais = qtd_letras
        letra_mais = frase[i]
        
    i += 1

print(f'A letra que apareceu mais vezes foi: "{letra_mais}"')
print(f'que apareceu {qtd_mais}x')