import os
import platform

def clean_screen():
    os.system("cls" if platform.system() == "Windows" else "clear")

def choice_valid(choices):
    choices = set(choices)
    while True:
        raw = input().strip()
        try:
            choice = int(raw)
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue

        if choice in choices:
            return choice

        print(f"Opção inválida. Escolha entre: {sorted(choices)}")
