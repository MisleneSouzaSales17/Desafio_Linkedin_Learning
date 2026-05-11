def encontrar_indices(lista, elemento):
    indices = []
    for i, valor in enumerate(lista):
        if valor == elemento:
            indices.append(i)
    return indices

# Exemplos de uso:
print(encontrar_indices([1, 2, 3, 2, 4, 2], 2))  
# Saída: [1, 3, 5]

print(encontrar_indices(["a", "b", "c", "a", "d"], "a"))  
# Saída: [0, 3]
print(encontrar_indices([10, 20, 30, 40], 50))  
# Saída: []