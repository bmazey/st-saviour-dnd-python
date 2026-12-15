import random
import time

from draw import draw_d20, draw_d6, draw_d4, draw_d100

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

    print('Your name is ' + name + ' and your role is ' + role + '.')
    print_dramatic_text('You were walking in the forest when a Dragon appeared! It seemed very irritated and angry. If you dont stop it it will destroy everything!')
    print_dramatic_text('You have to roll a d100 to see if you can defeat it!')
    print_dramatic_text(' You will have to roll over a 75 to defeat it!')


    
    input('Press Enter to roll a d100.')
    roll = random.randint(1, 100)
    draw_d100(roll)

    if roll > 75:
        print_dramatic_text('You rolled a ' + str(roll) + ' and defeated the Dragon! You Win :D! Nice one!' + name + '!')
    else:
        print_dramatic_text('You rolled a ' + str(roll) + ' and got crushed by the Dragon! You Lose D: Try again!' + name + '!')
