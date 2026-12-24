import pyperclip
import os

FILE_NAME = r'D:\Documents\Data Analytics\Practice Files\Python Files\Projects\Mini Project 9 - Password manager\passwords.txt'

def save_password():
    username = input('Enter username: ')
    password = input('Enter password: ')

    with open(FILE_NAME, "a") as f:
        f.write(f'{username}<||>{password}\n')

def get_password():
    username = input('Enter username: ')
    with open(FILE_NAME, "r") as f:
        for line in f:
            if username in line:
                password = line.strip().split('<||>')[1]
                pyperclip.copy(password)
                print('Password copied to clipboard.')
                break
            else:
                print('Username not found!')


def main():
    while True:
        print('1. Save Password')
        print('2. Get Password')
        print('3. Exit')
        choice = input('Choose an option: ')

        if choice == '1':
            save_password()
        elif choice == '2':
            get_password()
        elif choice == '3':
            print('Exiting...')
            break
        else:
            print('Invalid choice! Please try again.')


main()