import random


def round(options, messsages):
      userSelection = None
      while True:
            print('Select a number from options: ')
            print('')
            print('0 - Rock')
            print('1 - Paper')
            print('2 - Scissors')
            print('')
            userSelection = input('Your selection: ')
            print('\n')
            try:
                  userSelection = int(userSelection)
                  
            except Exception as e:
                  print('ERROR: Your input is not a number')
                  print('\n')
                  continue
            if userSelection in [0,1,2]:
                  break
            else:
                  print('Your selection its out of range! Try again')
                  print('\n')

      pc = random.randrange(0,2)
      results = {
            'win': [[0,2], [1,0], [2,1]],
            'loose': [[0,1], [1,2], [2,0]],
            'draw': [[0,0], [1,1], [2,2]]
      }
      print(options[userSelection][pc])

      if [userSelection, pc] in results["win"]:
            print(messsages[0])
      elif [userSelection, pc] in results["loose"]:
            print(messsages[1])
      else:
            print(messsages[2])



options = [["""
    _______                   _______
---'   ____)                 (____   '---
      (_____)               (_____)
      (_____)               (_____)
      (____)                 (____)
---.__(___)                   (___)__.---

     YOU                         PC
""","""
    _______                  _______
---'   ____)            ____(____   '----
      (_____)          (______
      (_____)          (_______
      (____)            (_______
---.__(___)                (_________.---
                  
   YOU                           PC
""","""
    _______                    _______
---'   ____)              ____(____   '---
      (_____)            (______
      (_____)           (__________
      (____)                  (____)
---.__(___)                    (___)__.---
                  
   YOU                           PC
"""],["""
     _______                  _______
---'    ____)____            (____   '---
           ______)          (_____)
          _______)          (_____)
         _______)            (____)
---.__________)               (___)__.---
                                          
   YOU                           PC
""","""
     _______                 _______
---'    ____)____       ____(____   '----
           ______)     (______
          _______)     (_______
         _______)       (_______
---.__________)            (_________.---
                  
   YOU                           PC
""","""
     _______                   _______
---'    ____)____         ____(____   '---
           ______)       (______
          _______)      (__________
         _______)             (____)
---.__________)                (___)__.---
                  
   YOU                           PC
"""],["""
    _______                   _______
---'   ____)____             (____   '---
          ______)           (_____)
       __________)          (_____)
      (____)                 (____)
---.__(___)                   (___)__.---
                                          
   YOU                           PC
""","""
    _______                  _______
---'   ____)____        ____(____   '----
          ______)      (______
       __________)     (_______
      (____)            (_______
---.__(___)                (_________.---
                  
   YOU                           PC
""","""
    _______                    _______
---'   ____)____          ____(____   '---
          ______)        (______
       __________)      (__________
      (____)                  (____)
---.__(___)                    (___)__.---
                  
   YOU                           PC
"""]]
messsages=[r"""
__   __           __        ___       _ 
\ \ / /__  _   _  \ \      / (_)_ __ | |
 \ V / _ \| | | |  \ \ /\ / /| | '_ \| |
  | | (_) | |_| |   \ V  V / | | | | |_|
  |_|\___/ \__,_|    \_/\_/  |_|_| |_(_)
""", r"""
 ____   ____  __        __            _____ _____ 
|  _ \ / ___| \ \      / /__  _ __   |_   _|_   _|
| |_) | |      \ \ /\ / / _ \| '_ \    | |   | |  
|  __/| |___    \ V  V / (_) | | | |   | |   | |  
|_|    \____|    \_/\_/ \___/|_| |_|   |_|___|_|  
                                        |_____|   
""", r"""
 ____                     
|  _ \ _ __ __ ___      __
| | | | '__/ _` \ \ /\ / /
| |_| | | | (_| |\ V  V / 
|____/|_|  \__,_| \_/\_/  
"""]

while True:
      round(options, messsages)

      print('Do you want to keep playing?')
      print('Y = Yes')
      print('N = No')
      play = input('Your selection: ')

      try:
            play = play.upper()
      except Exception as e:
            print('Your input is not a valid letter "Y" or "N"')
      if play == 'Y':
            pass
      else: 
            break

