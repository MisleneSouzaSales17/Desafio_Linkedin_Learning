import json

def salvar_dicionario(dicionario, nome_arquivo):
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        json.dump(dicionario, f, ensure_ascii=False, indent=4)

# Exemplo de uso:
dados = {"nome": "Mislene", "cidade": "Palmas", "idade": 25}
salvar_dicionario(dados, "dados.json")

import json

def ler_dicionario(nome_arquivo):
    with open(nome_arquivo, "r", encoding="utf-8") as f:
        return json.load(f)

# Exemplo de uso:
dados_carregados = ler_dicionario("dados.json")
print(dados_carregados)
# Saída: {'nome': 'Mislene', 'cidade': 'Palmas', 'idade': 25}
