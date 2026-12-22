entrada = input('[E]ntrar [S]air: ')
senha = input('Senha: ')

senha_certa = '12345'

if (entrada == 'E' or entrada == 'e') and senha == senha_certa:
    print('Entrar')
else: print('Sair')

