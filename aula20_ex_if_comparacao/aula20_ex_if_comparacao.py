valor1 = input("Digite um valor: ")
valor2 = input("Digite o segundo valor: ")

valor1_float = float(valor1)
valor2_float = float(valor2)

if valor1_float > valor2_float:
    print(f"{valor1_float=} é maior que o {valor2_float=}")
elif valor2_float > valor1_float:
    print(f"{valor2_float=}é maior que o {valor1_float=}")
else:
    print("Os valores são iguais")