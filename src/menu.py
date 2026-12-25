import os
from assets import stats
from src.game import start

def main_menu(from_path):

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
            print("Exiting programm :)")
        else:
            from_path = chosen

def choose(option):
    try:
        value = int(option)
        if value == 1:
            result = start("assets/game_info.txt")
            return result

        elif value == 2 :
            return "assets/upgrades.txt"
        elif value == 3 :
            return statist("assets/statistics.txt")
        elif value == 4:
            return "assets/settings.txt"
        elif value == 5:
            return False
        elif value == 6:
            return "assets/main.txt"
        else:
            print("Invalid option")
            return "assets/main.txt"
    except ValueError:
        print("\033[91mInvalid input!\033[0m")
        return "assets/main.txt"

def statist(from_path):
    with open(from_path, "r") as file:
        final = file.read()
    final = final.format(
        amount=stats.amount,
        collect=stats.collect,
        money=stats.money,
    )
    return final

