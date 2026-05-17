import random

logs = []


def gameloop(player: list):
    for i in range(200):
        print("")
    global logs
    workday = player.get("work_day")
    shipped_packages = player.get("homes")
    fuel = player.get("fuel")
    x_pos = player.get("x_pos")
    y_pos = player.get("y_pos")
    if shipped_packages <= 0:
        end_game(player, "Udało ci się dostarczyć wszystkie paczki", True)
    if fuel <= 0:
        end_game(player, "Skończyło ci się paliwo!", False)
    if x_pos > 10000:
        end_game(player, "Opuściłeś teren swojego miasta", False)
    print(
        f"Dzień roboczy: {workday} | Pozostałe domy: {shipped_packages} | Dostępne paliwo: {fuel}l | Twoja lokalizacja: {x_pos}/{y_pos}"
    )
    print("Logi z podróży:")
    for log in logs:
        print(f"{log}")
    print("Co chcesz zrobić?")
    print("[1] Wyrusz w podróż")
    print("[2] Sprawdź dokładne statystyki")
    option = int(input("option~ "))
    match option:
        case 1:
            go_shipping(player)
        case 2:
            print(f""" 
Imię: {player["name"]}
Pozostały dystans: {player["distance"]}
Pozostałe domy: {shipped_packages}
Paliwo: {player["fuel"]}
Dzień roboczy: {player["workday"]}
""")


def go_shipping(player: list):
    for i in range(200):
        print("")
    global logs
    eventTable = [
        "packageDelivered",
        "tirePunctured",
        "deadEnd",
        "policeStop",
        "packageDelivered2",
        "packageDelivered3",
    ]
    print("Ile chcesz dzisiaj przejechać?")
    print("1km -> +10x ")
    print("5km = 1 trasa")
    print(
        "(Jeśli chcesz się cofnąć, podaj wynik ujemny lecz wtedy dystans do przebycia się zwiększy)"
    )
    distance = int(input("distance~ "))
    if distance >= 50:
        print("Za wysoki distans. Ustalam dystans 5km")
        distance = 5
    if distance < 5:
        print("Za niski dystans. Ustalam dystans 5km")
        distance = 5
    if player["fuel"] - 2 * distance < 0:
        print("Nie starczy ci paliwa na ten dystans. Ustalam dystans 5km")
        distance = 5
    for i in range(distance // 5):
        eventIndex = random.randint(0, len(eventTable) - 1)
        match eventIndex:
            case 0:
                player["homes"] -= 1
                print("SUKCES! Udało się dostarczyć paczkę!")
                logs.append(f"[{len(logs)}] - Udało się dostarczyć paczkę")
            case 1:
                print(
                    "O NIE! Trafiłeś/aś na gwoździa na drodze który przebił ci oponę!"
                )
                logs.append(
                    f"[{len(logs)}] - Trafiłeś/aś na gwoździa który przebił ci oponę"
                )
            case 2:
                print("O NIE! Skęciłeś/aś w ślepy zaułek")
                logs.append(f"[{len(logs)}] - Skręciłeś/aś w ślepy zaułek")
            case 3:
                player["homes"] -= 1
                player["x_pos"] += distance * 5
                print(
                    "O NIE! Zatrzymała cię policja! Na szczęście po kontroli, udało ci się dostarczyć paczkę lecz musiałeś/aś się cofnąć"
                )
                print(
                    "*Jako kara dystans zostanie policzony 1km -> +5x zamiast normalnej stawki*"
                )
                logs.append(
                    f"[{len(logs)}] - Kontrola policji i dostawa paczek po niższej stawce"
                )
            case 4:
                player["homes"] -= 2

                print(
                    "SUKCES! Okazało się że dwie z twoich paczek są 'po sąsiedzku' i udało ci się dostarczyć je za jednym zamachem"
                )
                print("*Odjęto dwie paczki zamiast jednej*")
                logs.append(f"[{len(logs)}] - Dostawa dwóch paczek jednocześnie")
            case 5:
                player["homes"] -= 3
                print(
                    "SUKCES! Okazało się że TRZY z twoich paczek są 'po sąsiedzku' i udało ci się dostarczyć je za jednym zamachem"
                )
                print("*Odjęto trzy paczki zamiast jednej*")
                logs.append(f"[{len(logs)}] - Dostawa trzech paczek jednocześnie")
        print(f"Liczba paczek która została do dostarczenia: {player['homes']}")
        player["distance"] -= (distance // 5) * 10
        player["fuel"] -= 2 * distance
        player["work_day"] += 1
    print("*Naciśnij ENTER aby kontynuować*")
    input()
    gameloop(player)


def end_game(player, ending: str, isSuccess: bool):
    if isSuccess:
        print(r""" 
  _____________ ___ ____  __._________ ___________ _________
 /   _____/    |   \    |/ _|\_   ___ \\_   _____//   _____/
 \_____  \|    |   /      <  /    \  \/ |    __)_ \_____  \ 
 /        \    |  /|    |  \ \     \____|        \/        \
/_______  /______/ |____|__ \ \______  /_______  /_______  /
        \/                 \/        \/        \/        \/ 
""")
        print(ending)
        print("TWOJE STATYSTYKI:")
        print(f"Pozostałe paliwo: {player['fuel']}l")
        print(f"Dzień roboczy: {player['work_day']}")
        print(f"Pozycja na mapie: {player['x_pos']}")
        print("Naciśnij ENTER aby opuścić grę")
        input()
        exit()
    else:
        print(r""" 
_________________________________________ __________________    _____    _______      _____   
\______   \______   \____    /\_   _____//  _____/\______   \  /  _  \   \      \    /  _  \  
 |     ___/|       _/ /     /  |    __)_/   \  ___ |       _/ /  /_\  \  /   |   \  /  /_\  \ 
 |    |    |    |   \/     /_  |        \    \_\  \|    |   \/    |    \/    |    \/    |    \
 |____|    |____|_  /_______ \/_______  /\______  /|____|_  /\____|__  /\____|__  /\____|__  /
                  \/        \/        \/        \/        \/         \/         \/         \/ 
""")
        print(ending)
        print("TWOJE STATYSTYKI:")
        print(f"Pozostałe paliwo: {player['fuel']}l")
        print(f"Dzień roboczy: {player['work_day']}")
        print(f"Pozycja na mapie: {player['x_pos']}")
        print("Naciśnij ENTER aby opuścić grę")
        input()
        exit()
