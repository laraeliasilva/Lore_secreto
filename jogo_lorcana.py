import random
import time

LORE_MAXIMO = 20   
PAUSA = 2          
lista_ranking = [] 


def boas_vindas():
    """Mostra a mensagem inicial e pergunta o nome do jogador."""
    print("Bem vindo(a) ao jogo")
    time.sleep(PAUSA)
    nome = input("Digite o seu nome: ")
    print(f"Boa sorte {nome}")
    time.sleep(PAUSA)
    return nome


def jogar(max_tentativas):
    """Sorteia o Lore e repete os palpites até o jogador acertar
    ou as tentativas acabarem.
    Devolve quantas tentativas ele usou, ou None se perdeu."""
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
        print(f"Derrota! Sua lore sorteada era {segredo}")
        return None


def jogar_niveis():
    """Percorre os níveis em ordem.
    Devolve o total de tentativas se o jogador vencer todos,
    ou None se ele perder em algum nível."""
    limites = [8, 6, 4]   # tentativas permitidas em cada nível
    total = 0

    for numero, max_tentativas in enumerate(limites, start=1):
        print(f"--- Nível {numero} ({max_tentativas} tentativas) ---")
        tentativas = jogar(max_tentativas)

        if tentativas is None:
            return None

        total += tentativas
        print(f"Você passou do nível {numero}!")

    return total


def mostrar_resultado(nome, tentativas):
    """Mostra a mensagem de vitória e o total de tentativas."""
    print(f"Parabéns!! {nome}, agora você é um Illumineer.")
    print(f"Você teve {tentativas} tentativas.")


def ranking(nome, total):
    """Adiciona o jogador à lista, ordena e mostra o ranking."""
    jogador = (total, nome)
    lista_ranking.append(jogador)
    lista_ranking.sort()

    print("--- RANKING ---")
    for posicao, (pontos, nome_jogador) in enumerate(lista_ranking, start=1):
        print(f"{posicao}º {nome_jogador} - {pontos} tentativas")



nome = boas_vindas()

while True:
    total = jogar_niveis()

    if total is None:
        print("Fim de jogo")
    else:
        mostrar_resultado(nome, total)
        ranking(nome, total)

    de_novo = input("Jogar de novo? (s/n) ")
    if de_novo != "s":
        break

print("Obrigado por jogar!")