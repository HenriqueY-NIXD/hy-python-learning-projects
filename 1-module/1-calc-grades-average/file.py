import json
from students import Student, Subject
from pathlib import Path

PATH = Path(__file__).parent / 'students.json'

def save(students):
    data = [
        {'name':s.name,'grades':{sub.value:g for sub, g in s.grades.items()}}
        for s in students
    ]

    with open(PATH, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=2)
def load():
    try:
        with open(PATH, encoding='utf-8') as file:
            data = json.load(file)
    except json.JSONDecodeError:
        raise SystemExit(' students.json is broken. Fix it or delete it.')
    except FileNotFoundError:
        return []

    students = []

    for item in data:
        grades = {s: item['grades'].get(s.value, 0.0) for s in Subject }
        student = Student(item['name'], grades)

        students.append(student)

    return students