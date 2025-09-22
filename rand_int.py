# used for south park episodes
import os
import random
import pdb

# south park seasons and episodes in a 2d list
south_park_episodes = [
[x for x in range(13)]
,[x for x in range(18)]
,[x for x in range(17)]
,[x for x in range(17)]
,[x for x in range(14)]
,[x for x in range(17)]
,[x for x in range(15)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(14)]
,[x for x in range(10)]
,[x for x in range(10)]
,[x for x in range(10)]
,[x for x in range(10)]
,[x for x in range(10)]
,[x for x in range(10)]
,[x for x in range(10)]
,[x for x in range(2)]
]

def random_generator(num_of_episodes, season_list):
    count = 0
    # finding which episode from the total number of episodes
    exit = random.SystemRandom().randint(1, int(num_of_episodes))

    # find which season and episode the episode lands on
    for season in range(len(season_list)):
        for episode in range(len(season_list[season])):
            count+=1
            if count == exit:
                return f'Season {season + 1}\nEpisode {episode + 1}'
    
                    
x = ""
last = ""
os.system("clear")
while x != "quit":
    south_park_season_episode = random_generator(309, south_park_episodes)
    x = input(f'---------------------------------------------------------------------\nEnter a max number for the random number to be:\n---------------------------------------------------------------------\nSouth Park\n{south_park_season_episode}\n\n\n---------------------------------------------------------------------\n')
    if x == '':
        x = last

    try:
        if x == "quit":
            break
        os.system("clear")  

        # Doing this to make cryptographically secure random number
        rand = random.SystemRandom().randint(1, int(x))
        print(f'Random Number 1 to {x}: [{rand}]')
        last = x

    except ValueError as valueError:
        print(valueError)
        continue

print("The Program Has Closed")


