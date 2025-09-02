"""
  Gabriel Marques Arantes(155454)

  Método de Gauss-Seidel:

  O método de Gauss-Seidel é um algoritmo iterativo utilizado para resolver sistemas
  lineares(Ax = b). Ele é uma extensão do método de Jacobi, onde cada componente de "x"
  é atualizado imediatamente após ser calculado, utilizando os valores mais recentes
  disponíveis na mesma iteração. Isso resulta em convergência potencialmente mais rápida
  do que o método de Jacobi. O processo iterativo continua até que um critério de
  convergência seja alcançado, medido pela norma da diferença entre duas
  iterações consecutivas de "x", ou até um número máximo de iterações ser atingido.
  O método requer que a matriz "A" seja diagonalmente dominante ou simétrica e positiva
  definida para garantir convergência. Sendo que uma matriz diagoanalmente dominante é
  é uma matriz em que os termos da diagonal principal são maiores que a soma dos
  módulos dos termos da linha analisada. E uma matriz simétrica e positiva é uma matriz 
  que os termos embaixo da diagonal princiapal são iguais aos termos acima da diagonal 
  principal, e além disso, a matriz deve representar número real positivo.
  

  O código implementa o método iterativo de Gauss-Seidel para resolver o sistema. Ele 
  inicializa uma matriz "A", um vetor "b", uma estimativa inicial "x0", uma
  tolerância "tol" para critério de convergência, e um número máximo de iterações
  "max_iter". A função "GaussSeidel" itera sobre cada linha de "A", atualizando os valores
  de "x" com base nos valores mais recentes disponíveis na mesma iteração. A convergência
  é verificada pela norma da diferença entre "x" atual e "x" da iteração anterior. Retorna
  o vetor "x" convergente ou o último valor após "max_iter" iterações.
"""

import numpy as np  # importando a biblioteca numpy

# Função do método de Gauss-Seidel
def GaussSeidel(a, b, x, tol, iter_max):
    iter = 0  # Inicializa o contador de iterações
    n = len(a)  # Define o número de linhas da matriz a (ou A)
    x_antigo = x.copy()  # Copia o vetor x inicial para comparar na convergência
    while iter < iter_max:  # Loop enquanto o número de iterações for menor que o máximo permitido
        for i in range(n):  # Loop sobre cada linha da matriz a (ou A)
            soma = 0  # Inicializa a variável soma para acumular os termos do método de Gauss-Seidel
            for j in range(n):  # Loop sobre cada coluna da matriz a (ou A)
                if j < i:
                    soma += a[i][j] * x[j]  # Calcula a soma considerando os elementos já atualizados de x
                elif j > i:
                    soma += a[i][j] * x_antigo[j]  # Calcula a soma considerando os elementos antigos de x
            x[i] = (b[i] - soma) / a[i][i]  # Calcula o novo valor de x[i] usando o método de Gauss-Seidel
        if np.linalg.norm(x - x_antigo) < tol:  # Verifica a convergência comparando a norma do vetor x
            return x  # Retorna x se a condição de tolerância for satisfeita
        x_antigo = x.copy()  # Atualiza x_antigo para a próxima iteração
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

print("Resultado: ", GaussSeidel(A, b, x0, tol, max_iter))  # Chama a função GaussSeidel e imprime o resultado