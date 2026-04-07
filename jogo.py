#Criando variaveis para o jogo
import random
import time

player1 = int(input('choose a number:'))
player2 = random.randint(0,10)

print('The robot its choose its number...')
time.sleep(2)
print(f"Robot choose: ", player2)
time.sleep(1)

res = player1 + player2
if res % 2 == 0:
    print('Its even!')
else:
    print('Its odd!')