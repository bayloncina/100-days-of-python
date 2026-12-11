import random

# LIST
friends = ["Miriam", "Domenico", "Antonio", "Michele"]

friend_to_bill = random.randint(0, len(friends)-1)
print(f"Oggi il conto lo paga: {friends[friend_to_bill]}")

# estrae il nome direttamente dalla lista
friend_to_bill = random.choice(friends)

# lista di amici con indice [friend_to_bill]
print(f"Oggi il conto lo paga: {friend_to_bill}")
