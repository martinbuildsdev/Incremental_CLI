import os
from assets import stats
from src import economy


def start(from_path):

    running = True
    while running:
        menu = ""
        if os.path.isfile(from_path):
            with open(from_path, "r") as file:
                menu = file.read()
        else:
            menu = from_path
        
        print(menu)
        messeng = "\033[94mPlease select your option: \033[0m"
        player_input = input(messeng)
        chosen = choose(player_input)
        if chosen is False:
            running = False
            return "assets/main.txt"
        else:
            from_path = chosen

def choose(option):
    try:
        value = int(option)
        if value == 1:
            return False
        elif value == 2:
            result = game("assets/game_panel.txt")
            return result
        else:
            return "assets/main.txt"
    except ValueError:
        print("\033[91mInvalid input!\033[0m")
        return "assets/game_info.txt"

def game(from_path):
    table = ""
    running = True
    while running:
           
        with open(from_path, "r") as file:
                final = file.read()
        final = final.format(
                files=economy.files,
                money=economy.money,
            )
        print(final)
        messeng = "\033[94mPlease select your option: \033[0m"
        player_input = input(messeng)
        if int(player_input) == 1:
            running = False
            return False
        elif int(player_input) == 2:
            economy.remove_files(1)