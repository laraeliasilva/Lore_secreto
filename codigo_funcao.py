import random
import time

# ---------- Configurações ----------
LORE_MAXIMO = 20 # o Lore secreto é sorteado de 1 até este número
PAUSA = 2          # segundos de espera entre as mensagens


# ---------- Funções ----------
def boas_vindas():
    """Mostra a mensagem inicial e pergunta o nome do jogador."""
    print("Bem vindo(a) ao jogo")
    time.sleep(PAUSA)
    nome = input("Digite o seu nome: ")
    print(f"Boa sorte {nome}")
    time.sleep(PAUSA)
    return nome


def jogar (max_tentativas):
    """Sorteia o Lore e repete os palpites até o jogador acertar.
    Devolve quantas tentativas ele usou."""
    segredo = random.randint(1, LORE_MAXIMO)
    print("Sua Lore já foi sorteada!")
    time.sleep(PAUSA)

    tentativas = 0
    while tentativas < max_tentativas:
        palpite = int(input("Quanto de lore você acha que a carta sorteada tem? "))
        tentativas += 1


        if palpite > segredo:
            print("Esta lore é menor.")
        elif palpite < segredo:
            print("Esta lore é maior.")
        else:
            return tentativas
    else:
        print("Derrota")
        return None


def mostrar_resultado(nome, tentativas):
    """Mostra a mensagem de vitória e o total de tentativas."""
    print(f"Parabéns!! {nome}, agora você é um Illumineer.")
    print(f"Você teve {tentativas} tentativas.")


# ---------- Programa principal ----------
nome = boas_vindas()
tentativas = jogar(8)
if tentativas is None:
    print("Fim de jogo")
else:
 mostrar_resultado(nome,tentativas)
