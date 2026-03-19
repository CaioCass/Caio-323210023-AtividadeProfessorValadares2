usuario_a = {"Python", "Jogos", "Música", "IA"}
usuario_b = {"Java", "IA", "Música", "Caminhada"}

interesses_comum = usuario_a.intersection(usuario_b)

sugestoes_para_a = usuario_b.difference(usuario_a)

print(f"Interesses em comum: {interesses_comum}")
print(f"Sugestões para o Usuário A: {sugestoes_para_a}")