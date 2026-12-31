"""" Calculadora com while """
continuar = True
while continuar:
    operacao = input('\n ----- Calculadora -----\
    \n(+) Somar\
    \n(-) Subtrair\
    \n(*) Multiplicação\
    \n(/) Divisão\
    \nEscolha a operação que deseja ralizar: ')
    
# ------ Soma ------

    if operacao == '+':
        print('----- Soma ------')
        num1 = input('Primeiro número: ')
        num2 = input('Segundo número: ')
        try:
            num1_float = float(num1)
            num2_float = float(num2)
            print('---------------------')
            print(f'Seu resultado: {num1_float + num2_float}')
            print('---------------------')
            while continuar:
                print('Quer continuar?\
                    \n(s) -> sim\
                    \n(n) -> não')
                    
                resp = input().lower()

                if resp == 'n':
                    continuar = False
                elif resp == 's':
                    break
                else:
                    print('\nDigite apenas (s) ou (n)\n')
                    continue
        except:
            print('\nDigite apenas números')

# ------ Subtração ------

    elif operacao == '-':
        print('----- Subtração ------')
        num1 = input('Primeiro número: ')
        num2 = input('Segundo número: ')
        try:
            num1_float = float(num1)
            num2_float = float(num2)
            print('---------------------')
            print(f'Seu resultado: {num1_float - num2_float}')
            print('---------------------')
            while continuar:
                print('Quer continuar?\
                    \n(s) -> sim\
                    \n(n) -> não')
                    
                resp = input().lower()

                if resp == 'n':
                    continuar = False
                elif resp == 's':
                    break
                else:
                    print('\nDigite apenas (s) ou (n)\n')
                    continue
        except:
            print('\nDigite apenas números')

# ------ Multiplicação ------
    elif operacao == '*':
            print('----- Multiplicação ------')
            num1 = input('Primeiro número: ')
            num2 = input('Segundo número: ')
            try:
                num1_float = float(num1)
                num2_float = float(num2)
                print('---------------------')
                print(f'Seu resultado: {num1_float * num2_float}')
                print('---------------------')
                while continuar:
                    print('Quer continuar?\
                        \n(s) -> sim\
                        \n(n) -> não')
                        
                    resp = input().lower()

                    if resp == 'n':
                        continuar = False
                    elif resp == 's':
                        break
                    else:
                        print('\nDigite apenas (s) ou (n)\n')
                        continue
            except:
                print('\nDigite apenas números')

# ------ Divisão ------
    elif operacao == '/':
            print('----- Divisão ------')
            num1 = input('Primeiro número: ')
            num2 = input('Segundo número: ')
            try:
                num1_float = float(num1)
                num2_float = float(num2)
                print('---------------------')
                print(f'Seu resultado: {num1_float / num2_float}')
                print('---------------------')
                while continuar:
                    print('Quer continuar?\
                        \n(s) -> sim\
                        \n(n) -> não')
                        
                    resp = input().lower()

                    if resp == 'n':
                        continuar = False
                    elif resp == 's':
                        break
                    else:
                        print('\nDigite apenas (s) ou (n)\n')
                        continue
                    
            except:
                print('\nDigite apenas números')
    else:
        print('\nOperação não reconhecida!\
            \nTente novamente.')

print('Volte sempre')
        