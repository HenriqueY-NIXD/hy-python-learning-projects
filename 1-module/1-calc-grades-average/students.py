from enum import Enum

class Subject(Enum):
    MATH = 'Math'
    ENGLISH = 'English'

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = { subject: 0.0 for subject in Subject }

    def set_grade(self, subject, grade):
        self.grades[subject] = grade

    def get_grade(self, subject):
        return self.grades[subject]

    @property
    def average(self):
        return sum(self.grades.values()) / len(self.grades)

    @property
    def status(self):
        if self.average >= 7:
            return 'Passed'
        elif self.average < 5:
            return 'Failed'
        else:
            return 'Make-up exam'

def summary(students):
    print('\n --- Class Report ---\n')

    width = max((len(s.name) for s in students), default=0)
    summary = sum(s.average for s in students) / len(students) if len(students) > 0 else 0.0

    for i, s in enumerate(students, start = 1):
        remaining_string_space = width - len(s.name)
        print(f" {i:02d}. {s.name}{' '*remaining_string_space} | Average: {s.average:.2f}")

    print(f'\n Class average: {summary:.2f}')