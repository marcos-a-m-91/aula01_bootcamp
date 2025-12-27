# Crie programa que o usuário digita o seu nome e retorna o número de caracteres

nome = str(input("Digite seu nome: "))
salario = float(input("Digite seu salário: "))
bonus_pct =  float(input("Digite o percentual do bônus: "))
bonus_const = 1000

bonus_final = bonus_const + (salario * bonus_pct)

print(f"Olá, {nome}. Seu bônus será de: {bonus_final}.")
