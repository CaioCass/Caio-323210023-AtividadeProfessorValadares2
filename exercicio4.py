import string

alfabeto_base = set(string.ascii_lowercase + " ")

frase_1 = "exemplo de frase valida"
frase_2 = "esta frase e invalida!"

caracteres_frase_1 = set(frase_1)
caracteres_frase_2 = set(frase_2)

valida_1 = caracteres_frase_1.issubset(alfabeto_base)
valida_2 = caracteres_frase_2.issubset(alfabeto_base)

caracteres_invalidos_2 = caracteres_frase_2.difference(alfabeto_base)

print(f"Frase 1 é válida? {valida_1}")
print(f"Frase 2 é válida? {valida_2}")

if not valida_2:
    print(f"Caracteres fora do alfabeto encontrados: {caracteres_invalidos_2}")