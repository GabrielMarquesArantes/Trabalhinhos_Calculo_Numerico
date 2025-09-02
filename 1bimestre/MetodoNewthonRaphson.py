"""
  Gabriel Marques Arantes(155454)

  Método de Newton-Raphson:

  O método de Newton-Raphson é uma técnica iterativa para encontrar raízes de uma função.
  Começando com uma estimativa inicial, ele ajusta sucessivamente essa
  estimativa com base na inclinação local da função (derivada), movendo-se em direção à
  raiz. Isso geralmente resulta em convergência rápida, especialmente quando a
  estimativa inicial está próxima da raiz. Porém, é sensível à escolha inicial e pode
  falhar se a derivada se aproximar de zero ou se houver múltiplas raízes próximas.

  Ele calcula o valor da derivada função inicial f(x), então utiliza a fórmula de
  Newton-Raphson (x1 = x0 - (f_x0 / df_x0)), para encontrar o valor da raiz, sendo que 
  a derivada é df_x0. Então calcula-se o erro relativo. Caso ele seja maior que a
  tolerância, ele continua o processo. Porém, caso ele for menor que a tolerância
  retorna a raiz encontrada. Além disso, caso o método não convergir dentro do limite
  máximo de iterações, ele imprime uma mensagem de erro.

  No algoritmo utilizado abaixo, foi colocado um limite de 20 iterações, e uma tolerância
  de 0.01 ou 1%, porém, como será impresso, foi necessário somente 3 iterações para
  atingir uma raiz satisfatória.
"""

import math # Importando a biblioteca math para usar neperiano, calcular erro, etc.
iter_maxima = 20 # Número máximo de iterações
tolerancia = 0.01 # O erro máximo escolhido foi de 1%.

def f(x): # Define a função exemplo.
  return (math.e)**(-x) - x # Função utilizada como exemplo. e^-x - x

def f_derivada(x): # Define a derivada da função de exemplo.
  return -(math.e**-x) - 1 # Derivada da função exemplo.

def erro(x0, x1): # Função que calcula o erro.
  return math.fabs((x1 - x0) / x1)

# Função principal:
def main(x0): # O x0 é uma estimativa da raiz da função questão
  iter = 0 # Variável que conta o número de iterações
  while iter < iter_maxima: # Enquanto o número de iterações for menor que o máximo,
    iter += 1 # Adiciona 1 ao número de iterações
    f_x0 = f(x0) # Inicializa a variável f_x0 com o valor da função f(x0).
    df_x0 = f_derivada(x0) # Inicializa a variável df_x0 com o valor da derivada da função f(x0)

    x1 = x0 - (f_x0 / df_x0) # Calcula a nova estimativa da raiz por Newton-Raphson

    if erro(x0, x1) < tolerancia: # Se o erro calculado for menor que a tolerância(resposta foi achada)
      print(f"Raiz encontrada depois de {iter} iterações") # Imprime a quantidade de iterações usadas
      print('Raiz: ', x1) # Imprime a raiz encontrada
      return x1 # Retorna a raiz encontrada
      
    x0 = x1  # Atualiza x0 para x1

  # Caso não seja possivel achar um erro menor que a tolerância usando até a quantidade
  # máxima de iterações, ele imprime que não foi possivel achar a raiz.
  print(f"A raiz não foi encontrada dentro do limite de {iter} iterações")
  
main(0) # Chama a função principal com o valor de x0 escolhido