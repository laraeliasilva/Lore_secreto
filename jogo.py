import random
import time

print("Bem vindo(a) ao jogo" )
time.sleep(2)
nome = input("Digite o seu nome:")
print(f'Boa sorte {nome}')
time.sleep(2)
segredo = random.randint(1,10)   
print("Sua Lore, já foi sorteada!")
time.sleep(2)
tentativas = 0
while True:
  palpite = int(input('Quanto de lore você acha que a carta sorteada tem?'))
  tentativas += 1
  if palpite >= segredo:
    print("Esta lore é menor.")
  elif palpite <= segredo:
    print('Esta lore é maior.')
  if segredo == palpite:
        print(f"Parabens!! {nome},agora voce é um lllumineer.")
        print(f'Voce teve {tentativas} tentativas')
        break
