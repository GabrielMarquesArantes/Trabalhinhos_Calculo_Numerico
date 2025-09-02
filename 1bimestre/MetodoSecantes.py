"""
  Gabriel Marques Arantes(155454)

  Método das Secantes:

  O método da secante é uma técnica numérica utilizada para encontrar raízes de funções.
  Ele aproxima a raiz de uma função através de iterações que utilizam dois pontos iniciais.
  Em cada iteração, a reta secante entre esses dois pontos é utilizada para calcular uma
  nova aproximação da raiz. A cada novo passo, a secante é recalculada com o ponto mais
  recente e o anterior, até que a diferença entre as aproximações seja menor que uma
  tolerância pré-definida ou que o número máximo de iterações seja atingido.

 O algoritmo utilizado foi feito usando o método das secantes, com uma tolerancia de 1%,
 e o número máximo de iterações de 10. Porém, ao rodar o código, percebe-se que foram
 necessárias somente 3 iterações.
  """

import math
iter_limite = 10 # Número máximo de iterações
tolerancia = 0.01  # Tolerância de 1%.

def f(x):  # Define a função exemplo.
  return (math.e)**(-x) - x  # Função utilizada como exemplo. e^-x - x

def erro(x0, x1):  # Função que calcula o erro.
  return math.fabs((x1 - x0) / x1)

#Função principal:
def main(x0, x1):
  iter=0 # Inicia a variável de contagem de iterações.
  while iter < iter_limite: # Loop até o limite de iterações.
    
    iter += 1 # Incrementa a variável de contagem de iterações.
    
    x2 = x1 - f(x1) * (x0 - x1) / (f(x0) - f(x1))  # Expressão do método das secantes.
    
    print(f"Iteração {iter}: x2 = {x2}, erro = {erro(x2, x1) * 100:.2f}%") # Imprime o progresso
    if erro(x2, x1) < tolerancia:  # Caso o erro seja menor que 1%, o programa encerra
      print(f"\nCom tolerancia máxima de {tolerancia * 100}%:")
      print("A raíz é", x2) # Imprime a raíz encontrada
      return x2 # Retorna a raíz encontrada
    x0, x1 = x1, x2 # Atualiza os valores de x0 e x1

  # Caso a função não convergir dentro do limite de iterações, retorna uma mensagem de erro
  print(f"\nO método das secantes falhou após {iter} iterações")
  
main(0, 1)  # Chamada do caso de exemplo