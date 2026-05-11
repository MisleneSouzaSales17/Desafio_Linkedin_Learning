import random

def probabilidade_dados_mmc(*lados, tentativas=100000):
    resultados = []
    for _ in range(tentativas):
        jogada = [random.randint(1, l) for l in lados]
        resultados.append(sum(jogada))
    contagem = Counter(resultados)
    tabela = {resultado: contagem[resultado] / tentativas for resultado in sorted(contagem)}
    return tabela

# Exemplo de uso:
tabela_mmc = probabilidade_dados_mmc(6, 6, 8)  # dois dados de 6 lados e um de 8 lados
for resultado, prob in tabela_mmc.items():
    print(f"Soma {resultado}: {prob:.2%}")
