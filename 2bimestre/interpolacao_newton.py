'''
Gabriel Marques Arantes(155454)

Interpolação de Newton:

A interpolação polinomial de Newton é uma técnica para encontrar um polinômio que passa 
por um conjunto de pontos dados. Esse método é construído a partir de uma tabela de 
diferenças divididas, onde cada entrada na tabela representa a diferença dividida de 
ordens maiores. A principal vantagem do método de Newton é que ele permite a fácil 
adição de novos pontos ao polinômio sem a necessidade de refazer todos os cálculos 
anteriores. O polinômio é formado a partir de uma combinação linear dos termos de 
diferenças divididas, cada um multiplicado por produtos de termos da forma (z-x[i]) 
onde z é o ponto onde se deseja calcular a interpolação.

O código fornecido implementa o método de interpolação de Newton passo a passo. Ele 
começa definindo os pontos para a interpolação e calcula a tabela de diferenças 
divididas. Em seguida, o código utiliza essa tabela para construir o polinômio 
interpolador e estimar o valor da função em um ponto específico z. Além disso, o código 
calcula o erro relativo percentual verdadeiro ao comparar a estimativa com o valor real 
de ln(2). Por fim, o código gera um gráfico que visualiza tanto os pontos dados quanto 
curva interpolada, mostrando a precisão da estimativa.
'''

import numpy as np  # Importa a biblioteca numpy para manipulação de arrays e operações numéricas
import matplotlib.pyplot as plt  # Importa a biblioteca matplotlib para criação de gráficos

# Define a função de interpolação de Newton
def interpolacao_newton(x, y, z):
    n = len(x)  # Obtém o número de pontos fornecidos (n + 1)
    tabela_dif = np.zeros((n, n))  # Cria uma tabela de diferenças divididas preenchida com zeros

    for i in range(n): # Preenche a primeira coluna da tabela de diferenças divididas com os valores de y
        tabela_dif[i][0] = y[i]  # Atribui o valor yi na posição correspondente

    # Calcula as diferenças divididas de ordens superiores
    for j in range(1, n):  # Itera sobre as ordens de 1 até n-1
        for i in range(n - j):  # Itera sobre os elementos da tabela para calcular as diferenças divididas
            tabela_dif[i][j] = (tabela_dif[i+1][j-1] - tabela_dif[i][j-1]) / (x[i+j] - x[i])  # Calcula a diferença dividida

    x_termos = 1  # Inicializa a variável que acumulará os termos do polinômio
    yint = tabela_dif[0][0]  # Inicializa yint com o primeiro termo da interpolação, que é d0,0

    # Calcula o valor interpolado somando os termos do polinômio de Newton
    for ordem in range(1, n):  # Itera sobre as ordens de 1 até n-1
        x_termos *= (z - x[ordem - 1])  # Atualiza termos_x multiplicando pelo termo correspondente
        yint += tabela_dif[0][ordem] * x_termos  # Atualiza yint somando o termo correspondente do polinômio

    return yint, tabela_dif  # Retorna o valor interpolado em z e a tabela de diferenças divididas

# Define os pontos xi e yi
x = [1, 4, 5, 6]  # Lista dos valores xi
y = [0, 1.386294, 1.609438, 1.791759]  # Lista dos valores yi correspondentes

# Valor de z para estimar f(z)
z = 2

# Calcula o valor interpolado em z usando a função de interpolação de Newton
y_estimado, tabela_dif = interpolacao_newton(x, y, z)  # Chama a função e obtém o valor interpolado e a tabela de diferenças divididas

# Calcula o erro relativo percentual verdadeiro
valor_verdadeiro = np.log(2)  # Valor verdadeiro de ln(2)
erro_relativo_verdadeiro = abs((valor_verdadeiro - y_estimado) / valor_verdadeiro) * 100  # Calcula o erro relativo percentual verdadeiro

# Exibe o resultado da interpolação
print(f"Valor estimado de ln(2) usando interpolação de Newton: {y_estimado}")
# Exibe o erro relativo percentual verdadeiro
print(f"Erro relativo percentual verdadeiro: {erro_relativo_verdadeiro:.6f}%")


'''
# Cria um gráfico dos pontos dados e da curva interpolada
z_values = np.linspace(min(x), max(x), 100)  # Cria uma lista de valores z para plotar a curva interpolada
y_values = [interpolacao_newton(x, y, zi)[0] for zi in z_values]  # Calcula os valores y correspondentes para cada z

# Plota os pontos dados e a curva interpolada
plt.plot(x, y, 'bo', label='Pontos dados')  # Plota os pontos originais
plt.plot(z_values, y_values, 'r-', label='Polinômio interpolador')  # Plota a curva interpolada
plt.plot(z, y_estimado, 'go', label=f'Estimativa ln(2)={y_estimado:.6f}')  # Plota o ponto estimado
plt.xlabel('x')  # Define o rótulo do eixo x
plt.ylabel('f(x)')  # Define o rótulo do eixo y
plt.legend()  # Exibe a legenda do gráfico
plt.title('Interpolação Polinomial de Newton')  # Define o título do gráfico
plt.show()  # Mostra o gráfico
'''