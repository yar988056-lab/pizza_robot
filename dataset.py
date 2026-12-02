import pandas as pd

data1 = pd.read_excel('tablica/data.xlsx')

def show_data():
    print(data1)

def add_data():
    show_data()
    row = int(input('Введите номер строки: '))
    column = input('Введите название столбца: ')
    value = input('Введите новое значение: ')
    data1.at[row, column] = value
    print('Значение добавлено!')

def change_data():
    show_data()
    row = int(input('Введите номер строки: '))
    column = input('Введите название столбца: ')
    value = input('Введите новое значение: ')
    data1.at[row, column] = value
    print('Значение изменено!')

def delete_data():
    show_data()
    row = int(input('Введите номер строки: '))
    column = input('Введите название столбца: ')
    data1.at[row, column] = None
    print('Значение удалено!')

def save_data():
    data1.to_excel('tablica/data.xlsx', index=False)
    print('Изменения сохранены!')

def main():
    while True:
        print('1. Показать датасет')
        print('2. Добавить значение')
        print('3. Изменить значение')
        print('4. Удалить значение')
        print('5. Сохранить изменения')
        print('0. Выход')
        choice = input('Выберите действие: ')
        if choice == '1':
            show_data()
        elif choice == '2':
            add_data()
        elif choice == '3':
            change_data()
        elif choice == '4':
            delete_data()
        elif choice == '5':
            save_data()
        elif choice == '0':
            print('Программа завершена!')
            break
        else:
            print('Такого пункта нет!')
main()