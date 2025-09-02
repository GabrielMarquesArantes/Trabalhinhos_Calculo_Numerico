"""
  Gabriel Marques Arantes(155454)

  Método do Ponto fixo:

  O método do ponto fixo é um método iterativo utilizado para encontrar 
  a raiz aproximada de uma função f não linear baseado em um valor 
  inicial x0 e uma tolerância de erro ou limite de iterações. Sendo que o método 
  achara a raiz se ele encontrar uma raiz com erro menor que a tolerância de erro. 
  Porém, caso não encontre uma raiz com erro menor que a tolerância antes do limite 
  de iterações ser atingido, o método não retornará nenhuma raiz.

  O código a seguir calcula a raíz em busca que o erro calculado
  seja menor que a tolerancia. Este valor é escolhido baseado no
  quão preciso se deseja o resultado final. Na função utilizada, 
  a tolerancia usada é de 0.01. Porém caso ela não seja atingida
  pelo limite de iterações de 20, ela retorna que não foi possível
  achar a raíz.
"""

import math
iter_limite = 20 #Número máximo de iterações
tolerancia = 0.01 #Erro máximo

#Define a função f(x)
def f(x):
  return (math.e)**(-x) - x #função f(x) = e^(-x) - x

#Define a função g(x)
def g(x):
  return f(x) + x #função g(x) = f(x) + x

#Função que calcula o erro modularizado para a main para ser um meio para o fim das iterações
def erro(x0, x1):
  return math.fabs((x1 - x0) / x1)

#Função principal
def main(x0):
  iter = 0 #Número de iterações inicializado em zero.
  
  # O "while" para começar a função de iteração
  while iter < iter_limite:
    x1 = g(x0) #Calculo da nova estimativa
    iter += 1 #Incrementa o número de iterações
    if erro(x0, x1) < tolerancia: #Este if é para fazer o cálculo do erro em relação a tolerância, caso o erro for menor que a tolerância, o programa retorna a raíz
      print(f"A raiz foi encontrada após {iter} iterações pelo erro ser menor que a tolerância") #Impressão do número de iterações
      print(f"A raiz é: {x1}") #Imprimi a raiz
      return x0 #retorna a raiz encontrada
    x0 = x1 #Atualiza o valor de x0 para o valor de x1.

  print(f"Uma raiz não foi encontrada após o limite de {iter_limite} iterações.") #Imprime que o número de iterações foi atingido e a raiz não foi encontrada.

main(1)