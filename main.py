class StudentProfile:
    platform = "KodNest"
    total_students = 0

    def __init__(self, student_id, name, branch, score):
        self.student_id = student_id
        self.name = name
        self.branch = branch
        self.__score = score
        StudentProfile.total_students += 1

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, new_score):
        if 0 <= new_score <= 100:
            self.__score = new_score
        else:
            print("Invalid score. Score must be between 0 and 100.")

    @staticmethod
    def is_valid_score(score):
        if 0 <= score <= 100:
            return True
        else:
            return False

    @staticmethod
    def normalize_name(name):
        return name.strip().title()

    def get_placement_status(self):
        if 80 <= self.__score <= 100:
            return "Placement Ready"
        elif 60 <= self.__score <= 79:
            return "Needs More Practice"
        else:
            return "Not Ready"

    def display_profile(self):
        return (
            f"Student ID: {self.student_id}\n"
            f"Name: {self.name}\n"
            f"Branch: {self.branch}\n"
            f"Mock Score: {self.__score}\n"
            f"Placement Status: {self.get_placement_status()}\n"
            f"Platform: {StudentProfile.platform}"
        )

    @classmethod
    def from_string(cls, data):
        student_id, name, branch, score = data.split(",")

        name = cls.normalize_name(name)
        branch = branch.strip()

        return cls(
            student_id.strip(),
            name,
            branch,
            int(score.strip())
        )

    @classmethod
    def change_platform(cls, new_platform):
        cls.platform = new_platform

    @classmethod
    def show_total_students(cls):
        return f"Total Students: {cls.total_students}"


students = []


while True:

    print("\n===== Student Placement Tracker =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Score")
    print("4. Change Platform")
    print("5. Show Total Students")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":

        student_data = input("\nEnter student details: ")

        try:
            student_id, name, branch, score = student_data.split(",")

            student_id = student_id.strip()

            if any(student.student_id == student_id for student in students):
                print("Student ID already exists.")
                continue

            score = int(score.strip())

            if not StudentProfile.is_valid_score(score):
                print("Invalid score. Score must be between 0 and 100.")
                continue

            student = StudentProfile.from_string(student_data)

            students.append(student)

            print("Student added successfully.")

        except ValueError:
            print("Invalid format.")
            print("Please enter: ID,Name,Branch,Score")


    elif choice == "2":

        if len(students) == 0:
            print("No students found.")

        else:
            print()

            for student in students:
                print(student.display_profile())
                print()


    elif choice == "3":

        student_id = input("\nEnter Student ID: ").strip()

        found = False

        for student in students:

            if student.student_id == student_id:

                try:
                    new_score = int(input("Enter New Score: "))

                    if StudentProfile.is_valid_score(new_score):

                        student.score = new_score

                        print("Score updated successfully.")
                        print(f"Updated Score: {student.score}")
                        print(
                            f"Updated Status: "
                            f"{student.get_placement_status()}"
                        )

                    else:
                        print(
                            "Invalid score. "
                            "Score must be between 0 and 100."
                        )

                except ValueError:
                    print("Please enter a valid number.")

                found = True
                break

        if not found:
            print("Student not found.")


    elif choice == "4":

        new_platform = input("Enter Platform: ")

        StudentProfile.change_platform(new_platform)

        print("Platform changed successfully.")


    elif choice == "5":

        print()
        print(StudentProfile.show_total_students())


    elif choice == "6":

        print(
            "\nThank you for using the "
            "Student Placement Tracker."
        )

        break


    else:

        print(
            "Invalid choice. "
            "Please select an option from 1 to 6."
        )