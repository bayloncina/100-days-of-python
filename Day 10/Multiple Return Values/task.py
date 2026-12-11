def format_name(f_name, l_name):
    """Take a name and a last name and return a formatted name"""
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"


# print(format_name("AnGEla", "YU"))
# 💪 Questa è una sfida difficile! 💪 Scrivi un programma che restituisca Vero o Falso
# se un dato anno è bisestile. Un anno normale ha 365 giorni, gli anni bisestili
# ne hanno 366, con un giorno in più a febbraio.
# Il motivo per cui abbiamo gli anni bisestili è davvero affascinante,
# questo video gli rende ancora più giustizia.
# Ecco come calcolare se un particolare anno è bisestile.
# - su ogni anno divisibile per 4 senza resto
# - eccetto ogni anno divisibile per 100 senza resto
# - a meno che l'anno non sia anche divisibile per 400 senza resto
# Se l'inglese non è la tua prima lingua,
# o se la logica di cui sopra è confusa, prova a usare questo diagramma di flusso.


# def is_leap_year(year):
#    # se ogni anno è divisibile per 4
#    # per ogni anno divisibile per 4 ma non divisibile per 100
#    # per ogni anno divisibile per 4 non divisibile per 100 ma divisibile per 400
#
#     if year % 4 == 0:
#         if year % 100 == 0:
#             if year % 400 == 0:
#                 return True
#             else:
#                 return False
#         else:
#             return True
#     else:
#        return False
#
# print(is_leap_year(2024))


def my_function(a):
    if a < 40:
        return
        print("Terrible")
    if a < 80:
        return "Pass"
    else:
        return "Great"
print(my_function(25))