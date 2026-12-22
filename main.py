import importlib
import test


def print_menu():
    print('''
============================
Menu options
1. Run Test Module
2. Exit
3. Run
1. БыкиИкоровы
2. ГенераторПаролей
3. ГенераторСлучайныхЧисел
4. ИграВикторина
5. ИнформацияОстране
6. КаменьНожницыБумага
7. Крестики-Нолики
8. Русско-английскийПереводчик
9. СлучайнаяЦитата
10. СлучайнаяШуткаОпрограммистах
11. СлучайныйСовет
12. СлучайныйФакт
13. УгадайЧисло
14. ЧтоЗаПокемон
15. Шифрование
============================
''')


print("Hello! Welcome to Chinazes Tools!")

while True:
    print_menu()
    user_choice = input("Select a menu option number: ")
    print()

    if user_choice == '1':
        test.run()
    elif user_choice == '2':
        print("Bye!")
        break
    elif user_choice == '3':
        modules = {
            "1": "БыкиИкоровы",
            "2": "ГенераторПаролей",
            "3": "ГенераторСлучайныхЧисел",
            "4": "ИграВикторина",
            "5": "ИнформацияОстране",
            "6": "КаменьНожницыБумага",
            "7": "Крестики-Нолики",
            "8": "Русско-английскийПереводчик",
            "9": "СлучайнаяЦитата",
            "10": "СлучайнаяШуткаОпрограммистах",
            "11": "СлучайныйСовет",
            "12": "СлучайныйФакт",
            "13": "УгадайЧисло",
            "14": "ЧтоЗаПокемон",
            "15": "Шифрование"
        }
        num = input("Enter module number (1-15): ").strip()
        if num in modules:
            importlib.import_module(modules[num])
        else:
            print("Invalid module number.")
    else:
        print("Invalid choice. Try again.")
