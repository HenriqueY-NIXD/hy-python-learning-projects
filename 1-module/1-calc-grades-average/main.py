import os
import math
import subprocess
from enum import Enum
from students import Student, Subject, summary
import questionary
from questionary import Choice

class Page(Enum):
    HOME = '\n - Home -\n'
    DELETION = '\n - Deletion Mode -\n'
    CREATION = '\n - Creation Mode -\n'
    SELECTION = '\n - Selection Mode -\n'

def clear():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)

def print_home():
    print(page)
    print('\n Students '+ str(current_page+1) + '/' + str(students_max_length) + '\n\n')
    
    for i in range(qt_max_selection_screen_students):
        current_student_index = (current_page * 10) + (i + 1)
        if current_student_index > len(students):
            print()
            continue

        print(' ' + f"{current_student_index:0>2}" + ' - ' + students[(current_page * 10) + i].name)

def print_student(student):
    print(page)
    print(f'\n Student: {student.name}')

    for subject in Subject:
        print(f" {subject.value}: {student.get_grade(subject)}")

    print(f'\n Average: {student.average}')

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
    Command('+', 'to create a student'),
    Command('!', 'to delete a student'),
    Command('?', 'to summarize grades'),
    Command('-h', 'for help manual'),
    Command('-x', 'to exit'),
]

command_syntaxes = []
for i in commands:
    command_syntaxes.append(i.syntax)

message = ''
page = Page.HOME.value

while True:
    clear()

    print_home()

    if message != '':
        print(message)
    else:
        print('\n')

    command = input('\n Type student or command (Type -h for manual): ').lower()

    if command not in command_syntaxes and command not in (s.name for s in students):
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
            command = ''
            while command != 'exit':
                clear()

                print('\n Commands:')

                print(' Type a student by name or "ID:<id>" to select a student by ID')

                for i in commands:
                    print(f" Type {i.syntax} {i.description}")

                if manual_message != '':
                    print(manual_message)
                else:
                    print('\n')

                if command != 'exit':
                    manual_message = '\n Invalid Command!'
                else:
                    manual_message = ''

                command = input('\n Type "exit" to leave manual: ').lower()

            command = ''
        case '?':
            manual_message = ''
            command = ''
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

                command = input('\n Type "exit" to leave manual: ').lower()

            command = ''
        case '+':
            page = Page.CREATION.value
            manual_message = ''
            command = ''

            while True:
                clear()

                print_home()

                if manual_message != '':
                    print(manual_message)
                else:
                    print('\n')

                command = input('\n Type name of student to create or "exit" to leave creation mode: ').lower()

                invalid_commands = {c.syntax for c in commands} | {'y', 'n'}

                if command != 'exit' and command in invalid_commands:
                    manual_message = '\n Invalid Command or Name!'
                elif command == 'exit' or command not in invalid_commands:
                    break
                
            if command != 'exit':
                student_name = command
                command = ''
                
                while command != 'y' and command != 'n':
                    clear()

                    print_student(Student(student_name))
                    command = input(f'\n Do you really want to create \"{student_name}\" (Y/n)? ').lower()

                    if command == 'y':
                        students.append(Student(student_name))
                        students.sort(key=lambda s: s.name)

            command = ''
            manual_message = ''
            page = Page.HOME.value
        case '!':
            page = Page.DELETION.value
            manual_message = ''
            command = ''
            student = None

            while command != '!' and student == None:
                clear()

                print_home()

                if manual_message != '':
                    print(manual_message)
                else:
                    print('\n')
    
                if command != '!' and student == None:
                    manual_message = '\n Invalid Command or Name!'
                else:
                    manual_message = ''

                command = input('\n Type name of student for deletion or "!" to leave deletion mode: ').lower()

                if command != '!':
                    student = next((s for s in students if s.name == command), None)
            
            if command != '!':
                command = ''
                
                while command != 'y' and command != 'n':
                    clear()

                    print_student(student)
                    command = input(f'\n Do you really want to delete \"{student.name}\" (Y/n)? ').lower()

                    if command == 'y':
                        students.remove(student)

            command = ''
            manual_message = ''
            page = Page.HOME.value
        case '-x':
            break
        case _:
            student = next((s for s in students if s.name == command), None)

            if student == None:
                break

            page = Page.SELECTION.value
            manual_message = ''
            command = ''

            while command != 'y':
                clear()

                print_student(student)
                command = input(f'\n Do you want to change \"{student.name}\"\'s grade (N/y)? ').lower()

                if command == 'n':
                    break

                while True:
                    clear()
                    print(page)

                    choice = questionary.select(
                        f"\n Change {student.name}'s grade:",
                        choices=[Choice(f' {g.value}: {student.get_grade(g)}', value=g) for g in student.grades]
                        + [Choice(' [ Leave ]', value='leave')],
                    ).ask()

                    if choice in ('leave', None):
                        break

                    while True:
                        clear()
                        print(page)

                        if manual_message == '':
                            print()
                        else:
                            print(manual_message)

                        print(f"\n {choice.value}: {student.get_grade(choice)}")
                        grade = input('\n New grade: ').replace(',', '.')
                        
                        if grade.strip().replace(' ', '') == '':
                            break

                        try:
                            new_grade = float(grade)

                            if not 0 <= new_grade <= 10:
                               raise ValueError()
                        except ValueError:
                            manual_message = ' Grade must be valid number between 0 and 10.'
                            continue

                        if new_grade is not None:
                            student.set_grade(choice, float(new_grade))
                            break

                    manual_message = ''

            command = ''
            manual_message = ''
            page = Page.HOME.value
clear()