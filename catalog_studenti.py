class Student:
    def __init__(self, name, age, grade, email):
        self.name = name
        self.age = age
        self.grade = grade
        self.email = email

    def display(self):
        print("Nume: " + self.name + ", Varsta: " + str(self.age) + ", Nota: " + str(self.grade) + ", Email: " + self.email)

class Catalog:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_all(self):
        for s in self.students:
            s.display()

    # functia de cautare
    def find_by_name(self, name):
        for s in self.students:
            if s.name == name:
                return s
        return None

catalog = Catalog()

print("Adauga studenti, cand vrei sa te opresti scrie stop")

while True:
    name = input("Nume: ")
    if name == "stop":
        break
    age = input("Varsta: ")
    grade = input("Nota: ")
    email = input("Email: ")

    student = Student(name, age, grade, email)
    catalog.add_student(student)
    print("Gata, l-am adaugat")

print("Toti studentii:")
catalog.display_all()

nume = input("Pe cine cauti? ")
rezultat = catalog.find_by_name(nume)

if rezultat == None:
    print("Nu am gasit")
else:
    rezultat.display()