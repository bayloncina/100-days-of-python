# programming_dictionary = {
#     "Bug": "An error in a program that prevents the program from running as expected.",
#     "Function": "A piece of code that you can easily call over and over again.",
#     "Loop": "The action of doing something over and over again.",
# }
# Hai accesso a un database di student_scores nel formato di un dizionario.
# Le chiavi in student_scores sono i nomi degli studenti e i valori sono i loro voti d'esame.
# Scrivi un programma che converta i loro voti in voti scolastici.
# Al termine del programma, dovresti avere un nuovo dizionario chiamato student_grades
# che dovrebbe contenere i nomi degli studenti come chiavi e i voti assegnati
# come valori.
# Verrà controllata la versione finale del dizionario student_grades.
# **NON** modificare le righe 1-7 per cambiare il dizionario student_scores esistente.
#  
# Questi sono i criteri di valutazione:
# - Punteggi 91 - 100: Voto = "Eccellente"
# - Punteggi 81 - 90: Voto = "Superiore alle aspettative"
# - Punteggi 71 - 80: Voto = "Accettabile"
# - Punteggi 70 o inferiori: Voto = "Insufficiente" 



student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = student_scores

for key in student_grades:
    score = student_grades[key]
    if score >= 91 and score <= 100:
        student_grades[key] = "Eccellente"
    elif score >= 81 and score <= 90:
        student_grades[key] = "Superiore alle aspettative"
    elif score >= 71 and score <= 80:
        student_grades[key] = "Accettabile"
    elif score <= 70:
        student_grades[key] = "Insufficiente"

print(student_grades)