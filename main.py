## Symulator kuriera
import time
import random
from gameloop import gameloop

player = {}


def mainMenu():
    global player
    print(r""" 
  _________               .__          __              __            .__                 
 /   _____/__.__. _____  __ __|  | _____ _/  |_  ___________  |  | ____ _________|__| ________________   
 \_____  <   |  |/     \|  |  \  | \__  \\   __\/  _ \_  __ \ |  |/ /  |  \_  __ \  |/ __ \_  __ \__  \  
 /        \___  |  Y Y  \  |  /  |__/ __ \|  | (  <_> )  | \/ |    <|  |  /|  | \/  \  ___/|  | \// __ \_
/_______  / ____|__|_|  /____/|____(____  /__|  \____/|__|    |__|_ \____/ |__|  |__|\___  >__|  (____  /
        \/\/          \/            \/                     \/                \/           \/ 
""")
    print("Symulator Kuriera")
    print("Stworzony na potrzeby konkursu Gigathon 2026")
    time.sleep(2)
    print("*Naciśnij enter aby kontytuować*")
    input()
    for i in range(200):
        print("")
    print("Wybierz opcje")

    print("[1] Rozpocznij grę")
    option = int(input("option~ "))
    match option:
        case 1:
            print("Skonfiguruj swoją rozgrywkę")
            time.sleep(0.1)
            print(
                "Podaj imie swojego kuriera (jeśli żadne nie zostanie podane, zostanie wylosowane one za ciebie)"
            )
            name = input("name~ ")
            if name == None or name == "":
                names = ["Kacper", "Maciej", "Radosław", "Ola", "Kasia", "Olek"]
                name = names[random.randint(0, len(names) - 1)]
                print(f"Wylosowane imie to {name}")
            print(
                "Podaj dystans jaki chcesz przejechać (za każdy kilometr dystansu, otrzymujesz 3 domy do zebrania)"
            )
            distance = int(input("distance~ "))
            homes = distance * 3
            print("Podaj początkową ilość paliwa (10-100l)")
            fuel = int(input("fuel~ "))
            if fuel > 100 or fuel < 10:
                print("Nieprawidłowa ilość paliwa. Ustawiam na 50l")
                fuel = 50
            print("Podaj pozycje startową x (-1000, 0)")
            x_start_position = int(input("xStartPosition~ "))
            print("Podaj pozycje startową y (0, 5)")
            y_start_position = int(input("yStartPosition~ "))
            player = {
                "name": name,
                "distance": distance,
                "homes": homes,
                "fuel": fuel,
                "x_pos": x_start_position,
                "y_pos": y_start_position,
                "work_day": 1,
            }
            gameloop(player)

        case _:
            print("Nieprawidłowa opcja")
            time.sleep(3)
            for i in range(200):
                print("")
            mainMenu()


mainMenu()
