import random

PPT_CHOICES = {1, 2, 3}
PPT_LABEL = ("", "PEDRA", "PAPEL", "TESOURA")

def pc_play():
    return random.choice((1, 2, 3))

def winner(player, pc):
    # retorna 0 empate, 1 player ganha, -1 pc ganha
    if player == pc:
        return 0
    if (player, pc) in {(1, 3), (2, 1), (3, 2)}:
        return 1
    return -1