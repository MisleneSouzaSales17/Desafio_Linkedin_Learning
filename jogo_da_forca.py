import random

def jogo_da_forca():
    palavras = ["python", "programacao", "desafio", "computador", "inteligencia"]
    palavra = random.choice(palavras)
    letras_descobertas = ["_"] * len(palavra)
    tentativas = 6
    letras_erradas = []

    # Desenhos da forca em ASCII
    forca = [
        """
           ------
           |    |
                |
                |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
                |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
           |    |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|    |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|\\   |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|\\   |
          /     |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|\\   |
          / \\   |
                |
        =========
        """
    ]

    print("=== Jogo da Forca ===")
    print("Adivinhe a palavra!")

    while tentativas > 0 and "_" in letras_descobertas:
        print(forca[6 - tentativas])  # mostra o estado atual da forca
        print("\nPalavra:", " ".join(letras_descobertas))
        print(f"Tentativas restantes: {tentativas}")
        print("Letras erradas:", " ".join(letras_erradas))

        letra = input("Digite uma letra: ").lower()

        if letra in palavra:
            for i, l in enumerate(palavra):
                if l == letra:
                    letras_descobertas[i] = letra
            print("Boa! Você acertou uma letra.")
        else:
            if letra not in letras_erradas:
                letras_erradas.append(letra)
                tentativas -= 1
            print("Ops! Essa letra não está na palavra.")

    # Resultado final
    if "_" not in letras_descobertas:
        print("\nParabéns! Você venceu!")
        print("A palavra era:", palavra)
    else:
        print(forca[6])  # mostra a forca completa
        print("\nGame Over! Você perdeu.")
        print("A palavra era:", palavra)

# Executar o jogo
jogo_da_forca()
