from enum import Enum
from colors import CYAN, RESET, YELLOW, RED

class Subject(Enum):
    MATH = 'Math'
    ENGLISH = 'English'

class Student:
    def __init__(self, name, grades=None):
        self.name = name
        self.grades = grades if grades is not None else { subject: 0.0 for subject in Subject }

    def set_grade(self, subject, grade):
        self.grades[subject] = grade

    def get_grade(self, subject):
        return self.grades[subject]

    def status_of(average):
        if average >= 7:
            return 'Passed'
        if average >= 5:
            return 'Make-up exam'
        return 'Failed'

    def status_color(self, average):
        return {'Passed': CYAN, 'Make-up exam': YELLOW, 'Failed': RED}[self.status_of(average)]

    @property
    def average(self):
        return round(sum(self.grades.values()) / len(self.grades), 2)

    @property
    def status(self):
        return self.status_of(self.average)

def status_color(grade):
    if grade >= 7:
        return CYAN
    elif grade < 5:
        return RED
    else:
        return YELLOW
    
def summary(students):
    print(f'\n {CYAN}--- Class Report ---{RESET}\n')

    if not students:
        print(f' {RED}No students registered.{RESET}')
        return

    width = max((len(s.name) for s in students), default=0)
    summary = sum(s.average for s in students) / len(students) if len(students) > 0 else 0.0

    for i, s in enumerate(students, start = 1):
        remaining_string_space = width - len(s.name)
        print(f" {YELLOW}{i:02d}.{RESET} {s.name}{' '*remaining_string_space} | Average: {status_color(s.average)}{s.average:.2f}{RESET} | {s.status}")

    print(f'\n Class average: {status_color(summary)}{summary:.2f}{RESET}')