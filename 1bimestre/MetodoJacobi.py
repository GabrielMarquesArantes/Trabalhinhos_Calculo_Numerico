"""
  Gabriel Marques Arantes(155454)

  Método de Jacobi:

  O método de Jacobi é um algoritmo iterativo para resolver sistemas lineares "Ax=b",
  onde "A" é uma matriz diagonalmente dominante, lembrando que uma matriz diagonalmente 
  dominante é uma matriz em que os termos da diagonal principal são maiores que a soma 
  dos módulos dos termos da linha analisada. O método consiste em iterar sobre cada 
  linha de "A", substituindo o valor de "x" por uma média ponderada dos outros elementos
  da solução anterior, de forma a convergir para a solução do sistema. A cada iteração, 
  atualiza-se cada componente de "x" de acordo com uma média dos valores anteriores,
  ajustada pela matriz "A" e o vetor "b". O processo continua até que o critério de
  convergência seja atingido.


  O código implementa o método iterativo de Jacobi para resolver um sistema linear.
  Primeiro, define-se a matriz "A", o vetor "b", a estimativa inicial "x0", a tolerância
  "tol" e o numero máximo de iterações "max_iter".  A função Jacobi realiza iterações
  onde, para cada linha de "A", calcula-se um novo valor para "x" baseado nos valores
  anteriores. O processo continua até que a diferença entre "x" atual e anterior seja
  menor que "tol" ou até atingir "max_iter". O resultado converge ou o último valor
  de x é retornado e impresso.
"""

import numpy as np  # Importa a biblioteca numpy para trabalhar com as matrizes

# Função do método de Jacobi
def Jacobi(A, b, x0, tol, max_iter):
    iter = 0  # Inicializa o contador de iterações
    n = len(A)  # Define o número de linhas da matriz A
    x = x0  # Inicializa o vetor x com a estimativa inicial x0
    while iter < max_iter:  # Loop enquanto o número de iterações for menor que o máximo permitido
        x_antigo = x  # Armazena o valor anterior de x para calcular a norma posteriormente
        for i in range(n):  # Loop sobre cada linha da matriz A
            soma = 0  # Inicializa a variável soma para acumular os termos do método de Jacobi
            for j in range(n):  # Loop sobre cada coluna da matriz A
                if i != j:  # Verifica se não estamos na diagonal principal
                    soma += A[i][j] * x_antigo[j]  # Acumula o somatório A[i][j] * x_antigo[j]
            x[i] = (b[i] - soma) / A[i][i]  # Calcula o novo valor de x[i] usando o método de Jacobi
        if np.linalg.norm(x - x_antigo) < tol:  # Verifica a convergência comparando a norma do vetor x
            return x  # Retorna x se a condição de tolerância for satisfeita
        iter += 1  # Incrementa o contador de iterações
    return x  # Retorna x se atingir o número máximo de iterações sem convergir

A = np.array([
    [10, 1, 1],
    [1, 10, 1],  # Definindo a matriz A
    [1, 1, 10]
])

b = np.array([12, 12, 12])  # Define o vetor b como um array numpy

x0 = np.array([0, 0, 0])  # Define a estimativa inicial x0 como um array numpy

tol = 0.01  # Define a tolerância para critério de convergência

max_iter = 1000  # Define o número máximo de iterações permitidas


print("Resultado: ", Jacobi(A, b, x0, tol, max_iter)) # Chama a função Jacobi e imprime o resultado
