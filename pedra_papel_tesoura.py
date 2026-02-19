import logging
from logger_config import setup_logger
from cli import clean_screen, choice_valid
from game import PPT_CHOICES, PPT_LABEL, pc_play, winner
from placar import load_score

setup_logger()
log = logging.getLogger("ppt")

score_player, score_pc = load_score()

PLAY_AGAIN = {1, 2}

def menu(score_player, score_pc):
    clean_screen()
    print("===========================================")
    print("Bem Vindo ao jogo de Pedra, Papel e Tesoura")
    print("===========================================")
    print()
    print("PLACAR")
    print(f"Jogador: {score_player}")
    print(f"Computador: {score_pc}")
    print()
    print("Escolha seu lance:")
    print("1 - Pedra | 2 - Papel | 3 - Tesoura")
    return choice_valid(PPT_CHOICES)

def play_again():
    print()
    print("Jogar novamente? 1 - SIM | 2 - NÃO")
    return choice_valid(PLAY_AGAIN)

def show_round(player, pc):
    print("========")
    print(f"Sua Jogada: {PPT_LABEL[player]}")
    print(f"Computador: {PPT_LABEL[pc]}")
    print("========")

while True:
    player = menu(score_player, score_pc)
    pc = pc_play()
    show_round(player, pc)

    result = winner(player, pc)
    if result == 1:
        score_player += 1
        print("Você ganhou!")
    elif result == -1:
        score_pc += 1
        print("Computador ganhou!")
    else:
        print("Empate!")

    log.info("SCORE_UPDATE player=%d pc=%d", score_player, score_pc)

    if play_again() == 2:
        print("Encerrando, obrigado por jogar!")
        break
