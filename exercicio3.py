perm_rh = {"ver_salario", "editar_perfil"}
perm_ti = {"acesso_servidor", "editar_perfil"}

perm_funcionario_acumulado = perm_rh.union(perm_ti)

perm_arquivo_confidencial = {"acesso_servidor", "ver_salario"}

pode_acessar = perm_arquivo_confidencial.issubset(perm_funcionario_acumulado)

print(f"Permissões Totais do Funcionário: {perm_funcionario_acumulado}")
print(f"O funcionário possui acesso ao arquivo confidencial? {'Sim' if pode_acessar else 'Não'}")

outro_usuario = {"acesso_servidor"}
pode_acessar_outro = perm_arquivo_confidencial.issubset(outro_usuario)
print(f"Usuário apenas de TI possui acesso? {'Sim' if pode_acessar_outro else 'Não'}")