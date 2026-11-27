# Student Grade Tracker
# This program lets a teacher save students and their test scores.
# It can show averages, letter grades, and save everything to a file.


# The name of the file where we save the data
FILE_NAME = "grades.txt"


# This function turns a number score into a letter grade
def get_letter_grade(average):
    # Check the score from highest to lowest
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# This function finds the average of a list of scores
def get_average(scores):
    # If there are no scores, the average is 0
    if len(scores) == 0:
        return 0
    # Add all scores and divide by how many there are
    return sum(scores) / len(scores)


# This function asks the user for a score and makes sure it is valid
def ask_for_score():
    # Keep asking until we get a good number
    while True:
        text = input("Enter a score (0-100): ")
        # Try to change the text into a number
        try:
            score = float(text)
            # Make sure the number is between 0 and 100
            if 0 <= score <= 100:
                return score
            else:
                print("Score must be between 0 and 100.")
        # This runs if the user did not type a number
        except ValueError:
            print("That is not a number. Try again.")


# This function adds a new student
def add_student(students):
    # Get the name and clean it up
    name = input("Enter student name: ").strip().title()
    # Do not allow an empty name
    if name == "":
        print("Name cannot be empty.")
    # Do not allow the same student twice
    elif name in students:
        print(name, "is already in the list.")
    else:
        # Give the new student an empty list of scores
        students[name] = []
        print(name, "was added.")


# This function adds a score to a student
def add_score(students):
    name = input("Enter student name: ").strip().title()
    # Check if the student exists
    if name in students:
        score = ask_for_score()
        # Put the score at the end of the student's list
        students[name].append(score)
        print("Score added for", name)
    else:
        print("Student not found.")


# This function shows all students and their grades
def show_report(students):
    # If the dictionary is empty, there is nothing to show
    if len(students) == 0:
        print("No students yet.")
        return

    print()
    print("-" * 45)
    # Print the table header
    print(f"{'Name':<15}{'Scores':<6}{'Average':>10}{'Grade':>8}")
    print("-" * 45)

    # Go through each student one by one
    for name in students:
        scores = students[name]
        average = get_average(scores)
        grade = get_letter_grade(average)
        # Print one row of the table
        print(f"{name:<15}{len(scores):<6}{average:>10.1f}{grade:>8}")

    print("-" * 45)


# This function shows the best student and the class average
def show_stats(students):
    if len(students) == 0:
        print("No students yet.")
        return

    # Make a list of (name, average) tuples
    results = []
    for name in students:
        average = get_average(students[name])
        results.append((name, average))

    # Find the tuple with the biggest average
    best = results[0]
    for item in results:
        if item[1] > best[1]:
            best = item

    # Find the class average
    total = 0
    for item in results:
        total = total + item[1]
    class_average = total / len(results)

    # Use a set to find which letter grades the class has
    grades_used = set()
    for item in results:
        grades_used.add(get_letter_grade(item[1]))

    print("Top student:", best[0], "with", round(best[1], 1))
    print("Class average:", round(class_average, 1))
    print("Letter grades in class:", sorted(grades_used))


# This function removes a student
def remove_student(students):
    name = input("Enter student name to remove: ").strip().title()
    if name in students:
        # Delete the student from the dictionary
        del students[name]
        print(name, "was removed.")
    else:
        print("Student not found.")


# This function saves all students to a text file
def save_data(students):
    try:
        # Open the file for writing
        file = open(FILE_NAME, "w")
        for name in students:
            # Turn each score into text
            score_text = []
            for score in students[name]:
                score_text.append(str(score))
            # Write one line like: Ali,90.0,85.0
            line = name + "," + ",".join(score_text)
            file.write(line + "\n")
        file.close()
        print("Data saved to", FILE_NAME)
    except IOError:
        print("Error: could not save the file.")


# This function loads students from the text file
def load_data():
    students = {}
    try:
        # Open the file for reading
        file = open(FILE_NAME, "r")
        for line in file:
            # Remove the new line and split by commas
            parts = line.strip().split(",")
            name = parts[0]
            scores = []
            # The rest of the parts are scores
            for part in parts[1:]:
                if part != "":
                    scores.append(float(part))
            students[name] = scores
        file.close()
        print("Loaded", len(students), "student(s) from", FILE_NAME)
    # This runs if the file does not exist yet
    except FileNotFoundError:
        print("No saved file found. Starting fresh.")
    # This runs if the file has bad data inside
    except ValueError:
        print("The file has bad data. Starting fresh.")
        students = {}
    return students


# This function prints the menu
def show_menu():
    print()
    print("===== STUDENT GRADE TRACKER =====")
    print("1. Add a student")
    print("2. Add a score")
    print("3. Show report")
    print("4. Show class stats")
    print("5. Remove a student")
    print("6. Save and quit")


# This is the main function that runs the program
def main():
    # Load any saved data first
    students = load_data()

    # Keep showing the menu until the user quits
    running = True
    while running:
        show_menu()
        choice = input("Choose an option (1-6): ")

        # Do something based on the user's choice
        if choice == "1":
            add_student(students)
        elif choice == "2":
            add_score(students)
        elif choice == "3":
            show_report(students)
        elif choice == "4":
            show_stats(students)
        elif choice == "5":
            remove_student(students)
        elif choice == "6":
            save_data(students)
            print("Goodbye!")
            running = False
        else:
            print("Please choose a number from 1 to 6.")


# Start the program
main()
