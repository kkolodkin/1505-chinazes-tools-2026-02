import random

POKEDEX = [
    {"name": "bulbasaur", "id": 1, "types": ["grass", "poison"], "height": 0.7, "weight": 6.9, "abilities": ["overgrow", "chlorophyll"]},
    {"name": "charmander", "id": 4, "types": ["fire"], "height": 0.6, "weight": 8.5, "abilities": ["blaze", "solar-power"]},
    {"name": "squirtle", "id": 7, "types": ["water"], "height": 0.5, "weight": 9.0, "abilities": ["torrent", "rain-dish"]},
    {"name": "caterpie", "id": 10, "types": ["bug"], "height": 0.3, "weight": 2.9, "abilities": ["shield-dust", "run-away"]},
    {"name": "pidgey", "id": 16, "types": ["normal", "flying"], "height": 0.3, "weight": 1.8, "abilities": ["keen-eye", "tangled-feet"]},
    {"name": "pikachu", "id": 25, "types": ["electric"], "height": 0.4, "weight": 6.0, "abilities": ["static", "lightning-rod"]},
    {"name": "jigglypuff", "id": 39, "types": ["normal", "fairy"], "height": 0.5, "weight": 5.5, "abilities": ["cute-charm", "competitive"]},
    {"name": "meowth", "id": 52, "types": ["normal"], "height": 0.4, "weight": 4.2, "abilities": ["pickup", "technician"]},
    {"name": "psyduck", "id": 54, "types": ["water"], "height": 0.8, "weight": 19.6, "abilities": ["damp", "cloud-nine"]},
    {"name": "snorlax", "id": 143, "types": ["normal"], "height": 2.1, "weight": 460.0, "abilities": ["immunity", "thick-fat"]},
]


def play_game():
    while True:
        info = random.choice(POKEDEX)
        name = info["name"]

        print("\n" + "=" * 35)
        print("ЭТО ЧТО ЗА ПОКЕМОН?!")
        print("=" * 35)
        print(f"Подсказка 1: Тип — {', '.join(info['types'])}")
        print(f"Подсказка 2: Рост — {info['height']} м, Вес — {info['weight']} кг")

        attempts = 3
        while attempts > 0:
            guess = input(f"\nТвой вариант (попыток: {attempts}): ").strip().lower()

            if guess == name:
                print(f"Верно! Это {name.capitalize()} (№{info['id']} в Покедексе)!")
                break
            else:
                attempts -= 1
                if attempts == 2:
                    print(f"Неверно! Подсказка 3: Первая буква — '{name[0].upper()}', всего букв — {len(name)}.")
                elif attempts == 1:
                    print(f"Снова мимо! Подсказка 4: Способности — {', '.join(info['abilities'])}.")
                else:
                    print(f"Попытки закончились! Это был {name.capitalize()}.")

        again = input("\nСыграем еще раз? (да/нет): ").strip().lower()
        if again not in ("да", "д", "yes", "y"):
            print("Спасибо за игру!")
            break


if __name__ == "__main__":
    play_game()



    while True:
        target = random.choice(pokemon_list)
        info = get_pokemon_details(target["url"])
        name = info["name"]

        print("\n" + "=" * 35)
        print("ЭТО ЧТО ЗА ПОКЕМОН?!")
        print("=" * 35)
        print(f"Подсказка 1: Тип — {', '.join(info['types'])}")
        print(f"Подсказка 2: Рост — {info['height']} м, Вес — {info['weight']} кг")

        attempts = 3
        while attempts > 0:
            guess = input(f"\nТвой вариант (попыток: {attempts}): ").strip().lower()

            if guess == name:
                print(f"Верно! Это {name.capitalize()} (№{info['id']} в Покедексе)!")
                break
            else:
                attempts -= 1
                if attempts == 2:
                    print(f"Неверно! Подсказка 3: Первая буква — '{name[0].upper()}', всего букв — {len(name)}.")
                elif attempts == 1:
                    print(f"Снова мимо! Подсказка 4: Способности — {', '.join(info['abilities'])}.")
                else:
                    print(f"Попытки закончились! Это был {name.capitalize()}.")

        again = input("\nСыграем еще раз? (да/нет): ").strip().lower()
        if again not in ("да", "д", "yes", "y"):
            print("Спасибо за игру!")
            break


if __name__ == "__main__":
    play_game()
