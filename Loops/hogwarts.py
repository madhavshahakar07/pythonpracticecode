"""
students = {"Harry": "Gryffindor", "Hermione": "Gryffindor", "Ron": "Gryffindor", "Draco": "Slytherin"}

for student in students:
    print(student, students[student], sep = " is in ")
"""

students = [
    {"name":"hermoine","house":"gryfindor","patronus":"otter"}
]

for student in students:
    print(student["name"], student["house"], student["patronus"])

