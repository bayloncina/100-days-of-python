# def greet():
#     nome = input("Inserisci il tuo nome")
#     print(f"Il nome inserito è: {nome}")
#     print(f"Ciao {nome}")
#
#
# greet()
#
# def greet_with_name(name):
#     print(f"hello {name}")
#     print(f"How do toy do {name}")
#
# greet_with_name("Miriam")
#
# def life_in_weeks(age):
#     anni_da_vivere = 90 - age
#     settimane_da_vivere = anni_da_vivere * 52
#     print(f"Le settimane che ti restano da vivere sono {settimane_da_vivere}")
#
# life_in_weeks(37)

def greet_with(name, location):
    print(f"Hello, {name}!")
    print(f"What is it like in {location}!")

# greet_with("Ivan", "Barletta")

greet_with(location = "barletta",name ="Miriam")


# Functions with input

# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")
#
#
# greet_with_name("Jack Bauer")


def calculate_love_score(name1,name2):
    count_love = 0
    count_true = 0
    words_count = name1 + name2
    for letter in words_count.upper():
        if letter in "TRUE":
            count_true += 1

    print(count_true)
    for letter in words_count.upper():
        if letter in "LOVE":
            count_love += 1

    print(count_love)
    love_score = str(count_love) + str(count_true)
    print(love_score)


name_input_1 = input("Enter your name : ")
name_input_2 = input("Enter your name : ")
calculate_love_score(name_input_1,name_input_2)


    # TODO 1 Prendi i nomi di entrambe le persone e controlla il
    # numero di volte in cui compaiono le lettere della parola TRUE.
    #
    #
    # TODO 2 Poi controlla il numero di volte in cui compaiono le lettere della parola LOVE.
    #
    #
    # TODO 3 Quindi combina questi numeri per formare un numero a 2 cifre e stampalo.