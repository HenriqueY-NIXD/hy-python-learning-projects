import os
import math
import subprocess
from students import Student, summary

def clear():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


students = [
    Student(name) for name in "abcdefghijk"
]

current_page = 0
students_length = len(students)
students_max_length = math.ceil(students_length / 10) if students_length != 0 else 0
qt_max_selection_screen_students = 10

class Command():
    def __init__(self, syntax, description):
        self.syntax = syntax
        self.description = description

commands = [
    Command('>', 'to next page'),
    Command('<', 'to previous page'),
    Command('!', 'to delete a student'),
    Command('?', 'to summarize grades'),
    Command('-h', 'for help manual'),
    Command('-x', 'to exit'),
]

command_syntaxes = []
for i in commands:
    command_syntaxes.append(i.syntax)

message = ''

while True:
    clear()

    print('\n Students '+ str(current_page+1) + '/' + str(students_max_length) + '\n\n')

    for i in range(qt_max_selection_screen_students):
        if ((current_page * 10)) + i + 1 > len(students):
            print()
            continue

        print(' ' + f"{i+1:0>2}" + ' - ' + students[(current_page * 10) + i].name)

    if message != '':
        print(message)
    else:
        print('\n')

    command = input('\n Type student or command (Type -h for manual): ')

    if command not in command_syntaxes:
        message = '\n Invalid Command!'
    else:
        message = ''

    match command:
        case '<':
            if current_page > 0:
                current_page -= 1
        case '>':
            if students_max_length >= (current_page * 10):
                current_page += 1
        case '-h':
            while command != 'exit':
                clear()

                print('\n Commands:')

                print('- Type a student by name or "ID:<id>" to select a student by ID')

                for i in commands:
                    print(f"- Type {i.syntax} {i.description}")

                if manual_message != '':
                    print(manual_message)
                else:
                    print('\n')

                if command != 'exit':
                    manual_message = '\n Invalid Command!'
                else:
                    manual_message = ''

                command = input('\n Type "exit" to leave manual: ')
        case '?':
            manual_message = ''
            while command != 'exit':
                clear()

                summary(students)

                if manual_message != '':
                    print(manual_message)
                else:
                    print('\n')

                if command != 'exit':
                    manual_message = '\n Invalid Command!'
                else:
                    manual_message = ''

                command = input('\n Type "exit" to leave manual: ')
        case '-x':
            break


clear()