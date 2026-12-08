computer_games = [
    "Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
    "League of Legends", "Valorant", "Grand Theft Auto V", 
    "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
]

i = 0

sort_games = sorted(computer_games)

while i < len(sort_games):
    print(f'{i+1}: {sort_games[i]}')
    i += 1
