# Name: Ian Geofrey P. Sangalang | Section: IV-BSIT B | Activity: P5 | Date: 2026-11-27

import os

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")


def load_records():
    records = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.rstrip("\n").split("|")
                if len(parts) == 4:
                    records.append({"id": parts[0], "name": parts[1],
                                    "section": parts[2], "average": parts[3]})
    except FileNotFoundError:
        pass
    return records


def save_records(records):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for item in records:
            file.write(f"{item['id']}|{item['name']}|{item['section']}|{item['average']}\n")


def get_average():
    while True:
        try:
            value = float(input("General average (0-100): "))
            if 0 <= value <= 100:
                return value
            print("Average must be from 0 to 100.")
        except ValueError:
            print("Enter a numeric average.")


def add_record(records):
    student_id = input("Student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return
    if any(record["id"] == student_id for record in records):
        print("That ID already exists.")
        return
    name = input("Full name: ").strip()
    section = input("Course/Section: ").strip()
    if not name or not section:
        print("Name and course/section cannot be blank.")
        return
    average = get_average()
    records.append({"id": student_id, "name": name,
                    "section": section, "average": f"{average:.2f}"})
    save_records(records)
    print("Record saved.")


def display_records(records):
    if not records:
        print("No records yet.")
        return
    for record in records:
        print(f"{record['id']} | {record['name']} | {record['section']} | {record['average']}")


def search_record(records):
    student_id = input("ID to search: ").strip()
    for record in records:
        if record["id"] == student_id:
            print(record)
            return
    print("Student ID not found.")


def update_record(records):
    student_id = input("ID to update: ").strip()
    for record in records:
        if record["id"] == student_id:
            record["name"] = input(f"New name [{record['name']}]: ").strip() or record["name"]
            record["section"] = input(
                f"New course/section [{record['section']}]: ").strip() or record["section"]
            print("Enter the updated average.")
            record["average"] = f"{get_average():.2f}"
            save_records(records)
            print("Record updated.")
            return
    print("Student ID not found.")


def main():
    records = load_records()
    while True:
        print("\n1 Add 2 Display all 3 Search by ID 4 Update 5 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_record(records)
        elif choice == "2":
            display_records(records)
        elif choice == "3":
            search_record(records)
        elif choice == "4":
            update_record(records)
        elif choice == "5":
            save_records(records)
            print("Saved. Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
