import random
import time

from player import Player
from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.05):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?

    name = input('Name: ')
    print_dramatic_text('Welcome ' + name + ' to the coin flip game!')

    lives = 3
    flips = 0
    while lives > 0 and flips < 3:
        # 1 is heads and 2 is tails
        r = random.randint(1, 2)
        call = input('Call heads or tails: ')
        if r == 1:
            print('The coin lands on 👩')
        else:
            print('The coin lands on 🦅')
        if call == 'heads' and r == 1:
            print_dramatic_text('Correct! 😎')
            flips += 1
        elif call == 'tails' and r == 2:
            print_dramatic_text('Correct! 😎')
            flips += 1
        else:
            print_dramatic_text('Incorrect. 😬')
            lives -= 1

    if lives > 0:
        print_dramatic_text('Congratulations you win with ' + str(lives) + ' lives left! 💯')
    else:
        print_dramatic_text('Sorry -- you lose! 🥀')

    # name = input('Name: ')
    # print('Welcome ' + name + ' ...')

    # roll = player_1.roll_d20()
    # print_dramatic_text(player_1.name + ' rolled a ' + str(roll) + ' ...')
    # player_1.attack()
    # roll = player_1.roll_advantage()
    # print_dramatic_text(player_1.name + ' rolled a ' + str(roll) + ' with advantage!')

    # player_2 = Player('Miranda', 'Barbarian', 20)
    # player_2.attack()

    # name = input('Name: ')
    # role = input('Role: ')

    # player = Player(name, role, 10)
    # print('Your name is ' + player.name + ' and your role is ' + player.role + '.')
    # print_dramatic_text('Our adventure begins in a shady tavern ...')

    # input('Press Enter to roll a d6.')
    # roll = random.randint(1, 6)
    # draw_d6(roll)
