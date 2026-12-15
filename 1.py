import random

MIN_LIMIT = -10 ** 10
MAX_LIMIT = 10 ** 10


def get_int_input(prompt):
    """Запрашивает у пользователя целое число с проверкой."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")


def get_range():
    """Запрашивает у пользователя диапазон с проверкой корректности."""
    while True:
        low = get_int_input(f"Введите нижнюю границу диапазона "
                            f"({MIN_LIMIT} ... {MAX_LIMIT}): ")
        if not (MIN_LIMIT <= low <= MAX_LIMIT):
            print(f"Число должно быть в пределах от {MIN_LIMIT} до {MAX_LIMIT}.")
            continue

        high = get_int_input(f"Введите верхнюю границу диапазона "
                             f"({MIN_LIMIT} ... {MAX_LIMIT}): ")
        if not (MIN_LIMIT <= high <= MAX_LIMIT):
            print(f"Число должно быть в пределах от {MIN_LIMIT} до {MAX_LIMIT}.")
            continue

        if low > high:
            print("Нижняя граница должна быть меньше или равна верхней.")
            continue

        if low == high:
            print("Диапазон должен содержать хотя бы два числа.")
            continue

        return low, high


def play_round():
    """Одна партия игры. Возвращает количество попыток."""
    low, high = get_range()
    secret = random.randint(low, high)

    print(f"\nЯ загадал число в диапазоне [{low}, {high}]. Попробуйте угадать!")

    attempts = 0
    while True:
        guess = get_int_input("Ваш вариант: ")
        attempts += 1

        if guess == secret:
            print(f"\n🎉 Поздравляю! Вы угадали число {secret} "
                  f"за {attempts} {pluralize_attempts(attempts)}.")
            return attempts
        elif guess < secret:
            print("Мое число больше.")
        else:
            print("Мое число меньше.")


def pluralize_attempts(n):
    """Склонение слова 'попытка' по числу."""
    n_abs = abs(n) % 100
    n1 = n_abs % 10
    if 10 < n_abs < 20:
        return "попыток"
    if 1 < n1 < 5:
        return "попытки"
    if n1 == 1:
        return "попытку"
    return "попыток"


def ask_new_game():
    """Спрашивает, хочет ли пользователь сыграть ещё раз."""
    while True:
        answer = input("\nХотите сыграть ещё раз? (да/нет): ").strip().lower()
        if answer in ("да", "д", "yes", "y"):
            return True
        if answer in ("нет", "н", "no", "n"):
            return False
        print("Пожалуйста, ответьте 'да' или 'нет'.")


def main():
    print("=" * 50)
    print("  Игра 'Угадай число'")
    print("=" * 50)

    total_games = 0
    while True:
        play_round()
        total_games += 1

        if not ask_new_game():
            print(f"\nСпасибо за игру! Сыграно партий: {total_games}.")
            break


if __name__ == "__main__":
    main()
