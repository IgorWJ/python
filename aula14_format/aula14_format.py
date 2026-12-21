# Utilizando .format() 

a = "A"
b = "B"
c = 1.1

string = "a={}, b={} e c={:.2f}"
formato = string.format(a, b, c)

print(formato)

# Utilizando .format() com índices

d = "D"
e = "E"
f = 2.3

string_2 = "e={1}, f={2:.2f} e d={0}"
formato_2 = string_2.format(d, e, f)

print(formato_2)

# Utilizando .format() nomeando variáveis

g = "G"
h = "H"
i = 8.2

string_3 = "g={nome1}, h={nome2} e i={nome3:.3f}"
formato_3 = string_3.format(nome1=g, nome2=h, nome3=i)

print(formato_3)