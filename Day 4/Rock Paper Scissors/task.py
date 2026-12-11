import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

img_game = [rock, paper, scissors]

choice = int(input("Scegli 0 per SASSO, 1 per CARTA e 2 per FORBICI\n"))
if choice >= 0 and choice <= 2:
    print(img_game[choice])

choice_random = random.randint(0,2)
print("Il computer ha scelto: ")
print(img_game[choice_random])


if choice == choice_random:
    print("Pareggio")
elif choice == 0 and choice_random == 1:
    print("Il SASSO perde contro la CARTA. Game Over")
elif choice == 0 and choice_random == 2:
    print("Il SASSO vince contro le FORBICI. You Win")
elif choice == 1 and choice_random == 0:
    print("La CARTA Vince contro il SASSO. You Win")
elif choice == 1 and choice_random == 2:
    print("La CARTA perde contro le FORBICI. game Over")
elif choice == 2 and choice_random == 0:
    print("Le FORBICI perdono contro il SASSO. Game Over")
elif choice == 2 and choice_random == 1:
    print("Le FORBICI vincono contro la CARTA. You win")
else:
    print("Non hai fatto una scelta valida! You Lose")
