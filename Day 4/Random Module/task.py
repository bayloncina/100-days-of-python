import random

# random_integer = random.randint(1,10)
# print(random_integer)
#
# # genera numeri con la virgola tra 0 (compreso) e 1 (non compreso)
# random_number = random.random()
# print(random_number)
#
# # genera numeri tra a e b compresi con la virgola
# random_float = random.uniform(0, 10)
# print(random_float)

print("Benvenuti nel generatore di testa o croce")
num_random = random.randint(0, 1)
if num_random == 0:
    print("Heads")
else:
    print("Tails")