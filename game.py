import random
import time

from player import Player
from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.1):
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
    role = input('Role: ')

    # create a new player!
    player_one = Player(name, role)

    print('Your name is ' + player_one.name + ' and your role is ' + player_one.role + '.')

    player_two = Player('Scarla', 'Secret Gardner')
    print('Your name is ' + player_two.name + ' and your role is ' + player_two.role + '.')

    print_dramatic_text('Our adventure begins in a shady tavern ...')

    player_one.take_damage(33)
    player_one.take_damage(66)
    player_one.take_damage(11)

    player_two.take_damage(4)
    player_two.take_damage(94)
    player_two.take_damage(8)

    # input('Press Enter to roll a d20. ')
    # roll = random.randint(1, 20)
    # draw_d20(roll)
