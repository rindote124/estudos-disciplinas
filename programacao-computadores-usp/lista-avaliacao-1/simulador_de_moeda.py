import random

def cara_ou_coroa():
    
    resultado = random.randint(0, 1)

    if resultado == 0:
        return "Cara"
    else:
        return "Coroa"

# Simula o lançamento e armazena o resultado
resultado_do_lancamento = cara_ou_coroa()

# Imprime o resultado para o usuário
print(f"A moeda foi lançada...")
print(f"O resultado é: **{resultado_do_lancamento}**")

