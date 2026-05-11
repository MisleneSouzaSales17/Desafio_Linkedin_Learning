import time

def jogo_de_espera(segundos):
    print(f"Esperando {segundos} segundos...")
    for i in range(segundos, 0, -1):
        print(f"{i}...")
        time.sleep(1)  # pausa de 1 segundo
    print("Tempo esgotado! Fim do jogo.")

# Exemplo de uso:
jogo_de_espera(5)
