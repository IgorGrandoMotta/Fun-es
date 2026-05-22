def imprime_diagonal(matriz):
    c = 0
    for l in range(3):
        print(matriz[l][c])
        c += 1

def main():
    matriz = []
    for l in range(3):
        linha = []
        for c in range(3):
            valor = int(input(f"Digite os valorez da matriz 3x3 (posição {l +1}, {c +1}): "))
            linha.append(valor)
        matriz.append(linha)
    imprime_diagonal(matriz)

main()