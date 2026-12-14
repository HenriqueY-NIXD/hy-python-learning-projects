import json

from students import Student

PATH = 'students.json'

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
    except FileNotFoundError:
        return []

    students = []

    for item in data:
        student = Student(item['name'], item['grades'])

        students.append(student)

    return students