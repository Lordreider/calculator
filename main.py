# Calculator in Python
# Author Lordreider
# License: Apache License 2.0
# Date 18.08.2025

import math

while True:
    eingabe1 = input("Gebe die erste Zahl ein (oder 'q' zum Beenden): ")
    if eingabe1.lower() == 'q':
        print("Taschenrechner wurde beendet.")
        break

    try:
        num1 = float(eingabe1)
    except ValueError:
        print("Bitte eine gültige Zahl eingeben.")
        continue

    operation = input("Welche Operation? (+, - *, /, ^, sqrt): ")

    if operation == '+':
        num2 = float(input("Gebe die zweite Zahl ein: "))
        ergebnis = num1 + num2
    elif operation == '-':
        num2 = float(input("Gebe die zweite Zahl ein: "))
        ergebnis = num1 - num2
    elif operation == '*':
        num2 = float(input("Gebe die zweite Zahl ein: "))
        ergebnis = num1 * num2
    elif operation == '/':
        num2 = float(input("Gebe die zweite Zahl ein: "))
        if num2 != 0:
            ergebnis = num1 / num2
        else:
            ergebnis = "Fehler: Division durch Null!"
    elif operation == '^':
        num2 = float(input("Gebe die zweite Zahl ein: "))
        ergebnis = num1 ** num2
    elif operation.lower() == 'sqrt':
        if num1 >= 0:
            ergebnis = math.sqrt(num1)
        else:
            ergebnis = "Fehler: keine Wurzel aus negativer Zahl!"
    else:
        ergebnis = "Ungültige Operation!"

    print(ergebnis)