import webbrowser
import os

students = []

HTML_FILE = "students.html"

def update_html():
    html_content = """
    <html>
    <head>
        <title>Student Records</title>
        <style>
            body { font-family: Arial; background: #f4f4f4; }
            table { border-collapse: collapse; width: 60%; margin: auto; }
            th, td { border: 1px solid black; padding: 10px; text-align: center; }
            th { background-color: #333; color: white; }
            h2 { text-align: center; }
        </style>
    </head>
    <body>
        <h2>Student Record Management System</h2>
        <table>
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Age</th>
                <th>Course</th>
            </tr>
    
"""
    for s in students:
        html_content += f"""
            <tr>
                <td>{s[0]}</td>
                <td>{s[1]}</13td>
                <td>{s[2]}</td>
                <td>{s[3]}</td>
            </tr>
        """

    html_content += """
        </table>
    </body>
    </html>
    """

    with open(HTML_FILE, "w") as file:
        file.write(html_content)

    webbrowser.open("file://" + os.path.abspath(HTML_FILE))


def add_student():
    sid = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    students.append((sid, name, age, course))
    update_html()
    print("✅ Student added successfully!")


def view_students():
    if not students:
        print("No records found.")
        return
    for s in students:
        print(s)
    update_html()


def delete_student():
    sid = int(input("Enter Student ID to delete: "))
    global students
    students = [s for s in students if s[0] != sid]
    update_html()
    print("🗑 Student deleted successfully!")


def menu():
    while True:
        print("\n--- Student Record System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


menu()
