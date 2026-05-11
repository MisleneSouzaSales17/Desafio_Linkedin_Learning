def eh_palindromo(texto):
    # Remove espaços e coloca tudo em minúsculas
    texto = texto.replace(" ", "").lower()
    # Compara o texto com sua versão invertida
    return texto == texto[::-1]

# Exemplos de uso:
print(eh_palindromo("arara"))       # True
print(eh_palindromo("Ame a ema"))  # True
print(eh_palindromo("Python"))     # False
