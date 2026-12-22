import importlib

import test


def print_menu():
    print(
'''
============================
Menu options

1. Run Test Module
2. Exit
3. Run 1.py 2.py 3.py 4.py 5.py 6.py 7.py 8.py 9.py 10.py 11.py 12.py 13.py 14.py 15.py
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
