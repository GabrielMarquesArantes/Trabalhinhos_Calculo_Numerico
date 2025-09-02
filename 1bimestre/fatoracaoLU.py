"""
    Gabriel Marques Arantes(155454)

    FatoraçãoLU ou DecomposiçãoLU:

    A decomposição LU é uma técnica usada para resolver sistemas de
    equações lineares. Ela consiste em fatorar uma matriz (A) em duas matrizes,
    "L" (triangular inferior) e "U" (triangular superior), de forma que (A = LU).
    
    A matriz (L) tem 1s na diagonal principal e zeros acima dela, sendo que os números 
    abaixo da diagonal, são os fatores da eliminação de Gauss. Enquanto a matriz (U)
    tem zeros abaixo da diagonal principal.
    
    Assim, pela fatoração, se usa um vetor de respostas auxiliares(y1, y2, y3), que
    depois será usado para achar as raizes(x1, x2, x3) com base no vetor de respostas 
    auxiliares. Essa fatoração permite resolver sistemas lineares de forma mais 
    eficiente.

    O código realiza a decomposição LU de uma matriz A, fatorando-a em duas matrizes
    triangulares L (inferior) e U (superior). Utiliza essas matrizes para resolver um
    sistema através de substituições progressivas e regressivas, encontrando o vetor    
    solução x. Finalmente, imprime as matrizes L e U e o vetor solução x.
"""


import numpy as np #Importa a biblioteca numpy para trabalhar com as matrizes

# Função para realizar a fatoração LU
def DecomposicaoLU(A):
    n = len(A)  # Obtém o tamanho da matriz A (assumindo que A é uma matriz quadrada)
    L = np.eye(n)  # Inicializa matriz L como uma matriz identidade de tamanho nxn
    U = np.array(A, copy=True)  # Inicializa matriz U como uma cópia da matriz A

    for k in range(n-1):  # Para k = 0 até n-2 (não chega na última coluna pois o pivo da última não é relevante)
        for i in range(k+1, n):  # Para i = k+1 até n
            fator = U[i][k] / U[k][k]  # Calcula o fator de multiplicação
            L[i][k] = fator  # Define o elemento (i, k) de L como o fator
            for j in range(k+1, n):  # Para j = k+1 até n
                U[i][j] -= fator * U[k][j]  # Atualiza o elemento (i, j) de U

    return L, U  # Retorna as matrizes L e U

# Função para resolver o sistema linear e achar o vetor auxiliar y
def SubstituicaoProgressiva(L, b):
    n = len(b)  # Obtém o tamanho do vetor b
    y = np.zeros(n)  # Inicializa vetor y como um vetor de zeros de tamanho n

    for i in range(n):  # Itera sobre cada elemento de b
        y[i] = b[i]  # Inicializa y[i] com o valor correspondente de b[i]
        for j in range(i):  # Subtrai os termos já conhecidos de y
            y[i] -= L[i][j] * y[j]
        y[i] /= L[i][i]  # Divide pelo elemento diagonal L

    return y  # Retorna o vetor y

# Função para resolver o sistema linear e achar o vetor solução x com base no vetor y
def SubstituicaoRegressiva(U, y):
    n = len(y)  # Obtém o tamanho do vetor y
    x = np.zeros(n)  # Inicializa vetor x como um vetor de zeros de tamanho n

    for i in range(n-1, -1, -1):  # Itera de trás para frente sobre cada elemento de y
        x[i] = y[i]  # Inicializa x[i] com o valor correspondente de y[i]
        for j in range(i+1, n):  # Subtrai os termos conhecidos de x
            x[i] -= U[i][j] * x[j]
        x[i] /= U[i][i]  # Divide pelo elemento diagonal de U

    return x  # Retorna o vetor x

A = np.array([
    [3, -0.1, -0.2],  # Define a matriz A
    [0.1, 7, -0.3],
    [0.3, -0.2, 10]
])

b = np.array([7.85, -19.3, 71.4])  # Define o vetor b

L, U = DecomposicaoLU(A)  # Chama a função de decomposição LU

y = SubstituicaoProgressiva(L, b)  # Chama a função de substituição progressiva

x = SubstituicaoRegressiva(U, y)  # Chama a função de substituição regressiva

# Impressão dos resultados
print("Matriz L:")  # Imprime a matriz L
print(L)
print("\nMatriz U:")  # Imprime a matriz U
print(U)
print("\nVetor solução x:")  # Imprime o vetor solução x
print(x)
