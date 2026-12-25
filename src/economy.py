files = 1000
money = 0

def remove_files(n):
    global files, money
    files -= n
    money += n
    return files, money