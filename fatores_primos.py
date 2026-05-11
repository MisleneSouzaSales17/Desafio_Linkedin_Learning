def fatores_primos(n):
    fatores = []
    divisor = 2
    while n > 1:
        while n % divisor == 0:
            fatores.append(divisor)
            n //= divisor
        divisor += 1
    return fatores

# Exemplo de uso:
print(fatores_primos(60))  # Saída: [2, 2, 3, 5]