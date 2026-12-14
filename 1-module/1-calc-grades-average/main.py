from file import load, save
import os
import math
import subprocess
from enum import Enum
from students import Student, Subject, summary, status_color
import questionary
from questionary import Choice, Style
from colors import GREEN, RESET, CYAN, YELLOW, RED, WHITE

qt_max_selection_screen_students = 10

class Page(Enum):
    HOME = '\n - Home -\n'
    DELETION = '\n - Deletion Mode -\n'
    CREATION = '\n - Creation Mode -\n'
    SELECTION = '\n - Selection Mode -\n'

def clear():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)

def print_home():
    print(f"{CYAN}{page}{RESET}")
    print(f"\n Students {GREEN}{str(current_page+1)}{RESET}/{str(students_max_length)}\n\n")

    is_already_notified = False
    
    for i in range(qt_max_selection_screen_students):
        current_student_index = (current_page * qt_max_selection_screen_students) + (i + 1)

        if current_student_index > len(students):
            if len(students) != 0 or is_already_notified:
                print()
            else:
                print(' No students registered...')
                is_already_notified = True

            continue

        print(f" {YELLOW}{current_student_index:0>2}{RESET} - {students[(current_page * qt_max_selection_screen_students) + i].name}")

def print_student(student):
    print(CYAN + page + RESET)
    print(f'\n {YELLOW}Student:{RESET} {student.name}')

    for subject in Subject:
        print(f" {YELLOW}{subject.value}:{RESET} {student.get_grade(subject)}")

    print(f'\n {YELLOW}Average: {status_color(student.average)}{student.average:.2f}{RESET}')

students = load()

current_page = 0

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
    students_max_length = max(1, math.ceil(len(students) / qt_max_selection_screen_students))
    current_page = min(current_page, students_max_length - 1)

    clear()
    print_home()

    if message != '':
        print(message)
    else:
        print('\n')

    command = input(f"\n Type a {GREEN}student's name{RESET} or a {GREEN}command{RESET} (Type {GREEN}-h{RESET} for manual): ").strip().lower()

    if command not in command_syntaxes and command not in (s.name.lower() for s in students):
        message = RED + '\n Invalid Command!' + RESET
    else:
        message = ''

    match command:
        case '<':
            if current_page > 0:
                current_page -= 1
        case '>':
            if current_page+1 < students_max_length:
                current_page += 1
        case '-h':
            command = ''
            manual_message = ''
            while command != 'exit':
                clear()

                print(f"\n {CYAN}Commands:{RESET}")

                print(f" Type a {GREEN}student name{RESET} to select")

                for i in commands:
                    print(f" Type {GREEN}{i.syntax}{RESET} {i.description}")

                if manual_message != '':
                    print(manual_message)
                else:
                    print('\n')

                if command != 'exit':
                    manual_message = RED + '\n Invalid Command!' + RESET
                else:
                    manual_message = ''

                command = input(f"\n Type {GREEN}\"exit\"{RESET} to leave manual: ").strip().lower()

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
                    manual_message = RED + '\n Invalid Command!' + RESET
                else:
                    manual_message = ''

                command = input(f"\n Type {GREEN}\"exit\"{RESET} to leave summary: ").strip().lower()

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

                command = input(f"\n Type a {GREEN}student's name{RESET} to create or {GREEN}\"exit\"{RESET} to leave creation mode: ").strip()

                invalid_commands = {c.syntax for c in commands} | {'y', 'n', ''}

                if command.lower() != 'exit' and command.lower() in (s.name.lower() for s in students):
                    manual_message = RED + f'\n Student {CYAN}"{command}"{RED} already exists!' + RESET
                elif command.lower() != 'exit' and command.lower() in invalid_commands:
                    manual_message = RED + '\n Invalid Command or Name!' + RESET
                elif command.lower() == 'exit' or command.lower() not in invalid_commands:
                    break
                
            if command.lower() != 'exit':
                student_name = command
                command = ''
                
                while command != 'n':
                    clear()

                    print_student(Student(student_name))
                    command = input(f'\n Do you really want to create {CYAN}\"{student_name}\"{RESET} ({GREEN}Y{RESET}/{RED}n{RESET})? ').strip().lower()

                    if command == 'y' or command.strip() == '':
                        students.append(Student(student_name))
                        students.sort(key=lambda s: s.name.lower())
                        save(students)
                        break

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
                    manual_message = RED + '\n Invalid Command or Name!' + RESET
                else:
                    manual_message = ''

                command = input(f"\n Type a {GREEN}student's name{RESET} for deletion or {GREEN}\"!\"{RESET} to leave deletion mode: ").strip().lower()

                if command != '!':
                    student = next((s for s in students if s.name.lower() == command), None)
            
            if command != '!':
                command = ''
                
                while command != 'n':
                    clear()

                    print_student(student)
                    command = input(f'\n Do you really want to delete {CYAN}\"{student.name}\"{RESET} ({RED}N{RESET}/{GREEN}y{RESET})? ').strip().lower()

                    if command == 'y':
                        students.remove(student)
                        save(students)
                        break
                    elif command.strip() == '':
                        break

            command = ''
            manual_message = ''
            page = Page.HOME.value
        case '-x':
            break
        case _:
            student = next((s for s in students if s.name.lower() == command.lower()), None)

            if student == None:
                continue

            page = Page.SELECTION.value
            manual_message = ''
            command = ''

            while command != 'y':
                clear()

                print_student(student)
                command = input(f'\n Do you want to change {CYAN}{student.name}\'s{RESET} grade ({RED}N{RESET}/{GREEN}y{RESET})? ').strip().lower()

                if command != 'y':
                    break

                while True:
                    clear()
                    print(CYAN + page + RESET)

                    choice = questionary.select(
                        f"\n Change {student.name}'s grade:",
                        choices=[
                            Choice(
                                title=[('fg:ansiyellow', f' {g.value}'), ('', f': {student.get_grade(g):.2f}')],
                                value=g,
                            )
                            for g in student.grades
                        ] + [
                            Choice(title=[('fg:ansired', ' [ Leave ]')], value='leave')
                        ],
                        style=Style([('question', 'fg:ansicyan')]),
                    ).ask()

                    if choice in ('leave', None):
                        break

                    while True:
                        clear()
                        print(CYAN + page + RESET)

                        if manual_message == '':
                            print()
                        else:
                            print(manual_message)

                        print(f"\n {YELLOW}{choice.value}:{RESET} {student.get_grade(choice)}")
                        grade = input(f'\n {YELLOW}New grade:{RESET} ').replace(',', '.')
                        
                        if grade.strip().replace(' ', '') == '':
                            break

                        try:
                            new_grade = float(grade)

                            if not 0 <= new_grade <= 10:
                               raise ValueError()
                        except ValueError:
                            manual_message = f" {RED}Grade must be valid number between {WHITE}0 {RED}and {WHITE}10{RED}.{RESET}"
                            continue

                        student.set_grade(choice, new_grade)
                        save(students)
                        break

                    manual_message = ''

            command = ''
            manual_message = ''
            page = Page.HOME.value
clear()