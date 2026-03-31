import csv
import os

students = []

file_name = "students.csv"


# cargar datos
def load_data():
    if os.path.exists(file_name):
        file = open(file_name, "r")
        reader = csv.reader(file)
        
        for row in reader:
            student = {
                "id": row[0],
                "name": row[1],
                "age": int(row[2]),
                "course": row[3],
                "status": row[4]
            }
            students.append(student)
        
        file.close()


# guardar datos
def save_data():
    file = open(file_name, "w", newline="")
    writer = csv.writer(file)

    for s in students:
        writer.writerow([s["id"], s["name"], s["age"], s["course"], s["status"]])

    file.close()


# agregar estudiante
def add_student():
    print("\nAdd student")

    id = input("ID: ")

    # validar si ya existe
    for s in students:
        if s["id"] == id:
            print("ID already exists")
            return

    name = input("Name: ")

    try:
        age = int(input("Age: "))
    except:
        print("Wrong age")
        return

    course = input("Course: ")
    status = input("Status: ")

    new_student = {
        "id": id,
        "name": name,
        "age": age,
        "course": course,
        "status": status
    }

    students.append(new_student)
    save_data()

    print("Saved")


# mostrar estudiantes
def show_students():
    print("\nStudents list")

    if len(students) == 0:
        print("Empty")
    else:
        for s in students:
            print(s)


# buscar
def search_student():
    print("\nSearch")

    text = input("ID or name: ")
    found = False

    for s in students:
        if s["id"] == text or s["name"] == text:
            print(s)
            found = True

    if found == False:
        print("Not found")


# actualizar
def update_student():
    print("\nUpdate")

    id = input("ID: ")

    for s in students:
        if s["id"] == id:
            s["name"] = input("New name: ")

            try:
                s["age"] = int(input("New age: "))
            except:
                print("Wrong age")
                return

            s["course"] = input("New course: ")
            s["status"] = input("New status: ")

            save_data()
            print("Updated")
            return

    print("Not found")


# eliminar
def delete_student():
    print("\nDelete")

    id = input("ID: ")

    for s in students:
        if s["id"] == id:
            students.remove(s)
            save_data()
            print("Deleted")
            return

    print("Not found")


# menú
def menu():
    print("\n--- MENU ---")
    print("1 Add")
    print("2 Show")
    print("3 Search")
    print("4 Update")
    print("5 Delete")
    print("6 Exit")

    op = input("Option: ")
    return op


def main():
    load_data()

    op = ""
    while op != "6":
        op = menu()

        if op == "1":
            add_student()
        elif op == "2":
            show_students()
        elif op == "3":
            search_student()
        elif op == "4":
            update_student()
        elif op == "5":
            delete_student()
        elif op == "6":
            print("Bye")
        else:
            print("Wrong option")


main()