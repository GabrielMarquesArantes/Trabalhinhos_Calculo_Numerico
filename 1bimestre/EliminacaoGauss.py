"""
    Gabriel Marques Arantes(155454)

    Método da Eliminação de Gauss:

    O método da eliminação de Gauss serve para resolver sistemas de equações lineares.
    Primeiro, transforma-se a matriz de coeficientes em uma matriz triangular superior 
    usando operações nas linhas (troca de linhas, multiplicação de uma linha por um 
    escalar, adição de múltiplos de uma linha a outra). Esse processo é chamado de 
    eliminação progressiva. Depois, realiza a substituição regressiva para resolver o 
    sistema triangular superior, começando da última equação e substituindo os valores 
    encontrados nas outras equações. Dessa forma, é achada a solução do sistema de 
    equações.

    O código resolve um sistema de equações lineares usando a eliminação de Gauss.
    Primeiro, a função eliminacao_progressiva transforma a matriz original em uma matriz
    triangular superior. Em seguida, a função substituicao_regressiva resolve o sistema
    triangular superior resultante para encontrar as soluções das variáveis. Por fim, os
    resultados são arredondados para evitar pequenos erros numéricos, e são impressos.
"""


# Função da eliminação progressiva
def eliminacao_progressiva(A, b):
    n = len(A)  # Obtém o tamanho da matriz A
    for k in range(n):  # Itera sobre cada coluna pivô
        for i in range(k + 1, n):  # Itera sobre cada linha abaixo da linha pivô
            fator = A[i][k] / A[k][k]  # Calcula o fator de eliminação
            for j in range(k, n):  # Itera sobre cada elemento na linha atual para aplicar o fator de eliminação
                A[i][j] -= fator * A[k][j]  # Atualiza o elemento da matriz A
            b[i] -= fator * b[k]  # Atualiza o elemento correspondente do vetor b
    return A, b  # Retorna a matriz A e o vetor b modificados

# Função da substituição regressiva
def substituicao_regressiva(A, b):
    n = len(A)  # Obtém o tamanho da matriz A
    x = [0] * n  # Inicializa o vetor solução x com zeros
    for i in range(n - 1, -1, -1):  # Itera de trás para frente sobre as linhas da matriz
        soma_ax = 0  # Inicializa a soma dos produtos A[i][j] * x[j]
        for j in range(i + 1, n):  # Itera sobre as colunas à direita do elemento diagonal
            soma_ax += A[i][j] * x[j]  # Calcula a soma dos produtos
        x[i] = (b[i] - soma_ax) / A[i][i]  # Calcula o valor de x[i]
    return x  # Retorna o vetor solução x

# Matriz exemplo
A = [
    [3, -0.1, -0.2],  # Primeira linha da matriz A
    [0.1, 7, -0.3],   # Segunda linha da matriz A
    [0.3, -0.2, 10]   # Terceira linha da matriz A
]

# Vetor resposta
b = [7.85, -19.3, 71.4]  # Vetor b correspondente a "quarta coluna da matriz"

A_exe, b_exe = eliminacao_progressiva(A, b)  # Chama a função de eliminação progressiva

x = substituicao_regressiva(A_exe, b_exe) # Chama a função de substituição regressiva

x = [round(xi, 6) for xi in x]  # Arredonda cada elemento do vetor solução a 6 casas decimais

print("A solução do sistema é:", x)  # Imprime a solução do sistema