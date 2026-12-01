computer_games = [
    "Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
    "League of Legends", "Valorant", "Grand Theft Auto V", 
    "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
]

list_game = ''
count = 0
while count < len(computer_games):
    for i in range(len(computer_games)):
        number = i + 1
        number_game = str(number) + computer_games[i] + ' '
        list_game += number_game
        count += 1
print(list_game)