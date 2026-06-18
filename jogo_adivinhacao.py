# MINI PROJETO
from random import randint
from time import time
from os import system


num_sorteada = randint (0, 100)
tentativas = 0
inicio = time()

system('cls')
while True:
    chute = int(input('Digite um número inteiro: '))
    tentativas += 1
    
    if chute < num_sorteada:
        print('😒O número sorteado é maior! ')
    elif chute > num_sorteada:
        print('😏O número sorteado é menor! ')
    else:
        fim = time()
        tempo = fim - inicio
        print(f'Parabéns 😈 você acertou {tentativas} tentativas ')
        print(f'Tempo gasto {tempo:.1f} segundos')
        input('Enter para encerrar...')
        system('cls')
        break