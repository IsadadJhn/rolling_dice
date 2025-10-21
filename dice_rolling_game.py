import os
import random
while True:
    os.system('cls'if os.name=='nt' else'clear')
    choice = input('Roll the dice [y/n]: ').lower()
    if choice=='y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f'{die1} , {die2}')
        input("Tekan Enter untuk lanjut...")
    elif choice=='n':
        print('Thanks for Playing!')
        break
    else:
        print('invalid choice!')
        input("Tekan Enter untuk lanjut...")