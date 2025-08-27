# Faça um programa que leia um ângulo qualquer e mostre na tela o SENO E COSSENO e a TANGENTE desse ângulo.

import math # importando a biblioteca de matemática 

angulo=float(input('informe o valor do ângulo --->'))#criando a variavel angulo e pedindo a o valor ao usuario

an1=math.cos (angulo) # criando a variavel AN1 para cossendo
an2=math.sin(angulo) # criando a variavel AN2 para seno 
an3=math.tan(angulo) # criando a variavel  AN3 para tangente 

print(f'os valores em cosseno é  {an1}') # mostrando o resultado em cossendo 
print(f'os valores em seno é  {an2}')  # mostrando o resultado em seno 
print(f'os valores em tangente é  {an3}') # mostrando o resultdo em tangente 
