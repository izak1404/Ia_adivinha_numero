# Passo 1: Definir o intervalo inicial do número pensado (0 a 100)
min_num = 0  # limite mínimo do intervalo
max_num = 100  # limite máximo do intervalo

# Passo 2: Função para fazer a pergunta principal e receber resposta do usuário
def perguntar(valor):
    # Pergunta se o número pensado é maior que 'valor'
    resposta = input(f"O número que você pensou é maior que {valor}? (sim/não): ").lower()
    # Retorna True se a resposta for "sim", indicando que o número está acima do 'valor'
    return resposta == "sim"

# Passo 3: Loop para reduzir o intervalo até encontrar o número certo
while min_num < max_num:
    meio = (min_num + max_num) // 2  # calcula o valor médio do intervalo atual
    if perguntar(meio):
        # Se o número for maior que 'meio', ajusta o mínimo para 'meio + 1'
        min_num = meio + 1
    else:
        # Se não, ajusta o máximo para 'meio'
        max_num = meio

# Passo 4: Quando o loop terminar, min_num == max_num, que é o número pensado
print(f"O número que você pensou é {min_num}!")

# Passo 5: Confirmação final com o usuário se a IA acertou
acertou = input("Eu acertei? (sim/não): ").lower()
if acertou == "sim":
    print("Legal! Fico feliz em ter adivinhado seu número.")
else:
    print("Poxa! Que pena. Vou tentar melhorar na próxima vez.")
