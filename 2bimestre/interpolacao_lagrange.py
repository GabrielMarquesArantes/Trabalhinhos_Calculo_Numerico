'''
Gabriel Marques Arantes(155454)

Interpolação de Lagrange:

A interpolação polinomial de Lagrange é uma técnica utilizada para 
encontrar um polinômio que passa por um conjunto de pontos dados. 
Com n+1 pontos (x[0], y[0]), (x[1], y[1]), ..., (x[n], y[n]), o 
método constrói um polinômio L(x) que é a soma de polinômios básicos 
L[i](x). Cada polinômio L[i](x) é definido como o produto das frações 
(x - x[j])/(x[i] - x[j]) para todos j != i. A combinação ponderada dos 
valores y[i] com esses polinômios L[i](x) resulta no polinômio 
interpolador que passa por todos os pontos dados.

Este método é especialmente útil devido à sua simplicidade e à forma 
direta com que constrói o polinômio interpolador. Ele não requer a 
resolução de sistemas lineares, ao contrário de outros métodos de 
interpolação. No entanto, a interpolação de Lagrange pode ser sensível 
a oscilações para um número grande de pontos(fenômeno de Runge), que é 
o aumento do grau do polinômio interpolador, a medida que mais pontos 
de interpolação são utilizados, e por isso, é mais adequada para um 
número moderado de pontos.

O código fornecido implementa a interpolação de Lagrange conforme 
descrito. Primeiramente, ele define os conjuntos de pontos x e y, bem 
como o ponto z onde se deseja calcular a interpolação. A função 
"interpolaçao_lagrange" inicializa uma soma e, para cada ponto i, 
calcula um termo intermediário L, que é multiplicado pelas frações
(z - x[j])/(x[i]-x[j]) para j != i. Esse termo L é então somado à 
variável soma. Ao final, a variável soma contém o valor interpolado 
f(z). O código demonsta a aplicação do método tanto para polinômios 
de primeiro grau (usando dois pontos) quanto para polinômios de 
segundo grau (usando três pontos).
'''

# Função da interpolação de Lagrange
def interpolacao_lagrange(x, y, z):
    # Inicialize a variável soma para 0
    soma = 0.0

    # Para i de 0 a n (n é o comprimento da lista x menos 1)
    for i in range(len(x)):
        # Inicializa a variável L como y[i]
        L = y[i]

        # Para j de 0 a n
        for j in range(len(x)):
            # Se i é diferente de j, então calcula o termo L
            if i != j:
                L *= (z - x[j]) / (x[i] - x[j])

        # Soma o termo L à variável soma
        soma += L

    # O valor de soma agora contém o resultado da interpolação, ou seja, f(z)
    return soma

x = [1, 4, 6] # Valores de x
y = [0, 1.386294, 1.791759] # Valores de y

# Valor de z onde deseja encontrar a interpolação
z = 2

# Interpolação de Lagrange de primeiro grau (usando os dois primeiros pontos)
resultado_grau_1 = interpolacao_lagrange(x[:2], y[:2], z)
# Imprime o primeiro resultado
print(f"Interpolação de primeiro grau em z = {z}: {resultado_grau_1}")

# Interpolação de Lagrange de segundo grau (usando os três primeiros pontos)
resultado_grau_2 = interpolacao_lagrange(x[:3], y[:3], z)
# Imprime o segundo resultado
print(f"Interpolação de segundo grau em z = {z}: {resultado_grau_2}")