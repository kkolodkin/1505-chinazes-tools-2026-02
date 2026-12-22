import importlib

import test


def print_menu():
    print(
'''
============================
Menu options

1. Run Test Module
2. Exit
3. Run БыкиИкоровы ГенераторПаролей ГенераторСлучайныхЧисел ИграВикторина ИнформацияОстране КаменьНожницыБумага Крестики-Нолики Русско-английскийПереводчик СлучайнаяЦитата СлучайнаяШуткаОпрограммистах СлучайныйСовет СлучайныйФакт УгадайЧисло ЧтоЗаПокемон? Шифрование
============================
''')

print("Hello! Welcome to Chinazes Tools!")

while 1:
    print_menu()
    user_choice = input("Select a menu option number: ")
    print()
    
    if user_choice == '1':
        test.run()
    elif user_choice == '2':
        print("Bye!")
    elif user_choice =='3':
        num = input ("Enter module number (1-15): ").strip()
        if num in {str(i) for i in range (1,16)}:
            importlib.import_module(num)
        else:
            print ("Invalid module number.")
    else:
        print("Invalid choice. Try again.")
