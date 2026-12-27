"""
Faça um programa que pergunte a hora ao usuário e, baseando-se no horário 
descrito, exiba a saudação apropriada. Ex. 
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""

hora = input('Que horas são? ')

try:
    hora_int = int(hora)
    if hora_int < 12:
        print('Bom dia')
    elif hora_int < 18:
        print('Boa tarde')
    elif hora_int <=23:
        ("Boa noite")
    else: 
        print('O dia só tem 24 horas')
except: 
    print('Só é aceito números inteiros para hora.')