# Den Benutzer nach einer Zahl fragen.
# Überprüfen, ob die Zahl gerade oder ungerade ist.
# Das Ergebnis ausgeben.

user = int(input("Bitte geben Sie eine Zahl ein: "))

print(user)

if user % 2 == 0:
    print("Die Zahl ist gerade.")
else:
    print("Die Zahl ist ungerade.")