import csv
import os

FITNESS_FILE = "fitness_log.csv"
MEDICATION_FILE = "medication_log.csv"
SYMPTOM_FILE = "symptom_log.csv"


def initialize_files():
    if not os.path.exists(FITNESS_FILE):
        with open(FITNESS_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Steps", "Exercise", "Calories"])

    if not os.path.exists(MEDICATION_FILE):
        with open(MEDICATION_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Medication", "Time"])

    if not os.path.exists(SYMPTOM_FILE):
        with open(SYMPTOM_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Symptom/Note"])

# ---------------- HEALTH TIPS MODULE ---------------- #


def fitness_tip(steps, calories):
    if steps < 3000:
        return " Try to walk more today — aim for at least 5000 steps for better heart health."
    elif steps < 7000:
        return " Good effort! Keep up your routine to reach your daily movement goal."
    else:
        return " Excellent! You’re staying active — remember to hydrate and stretch."


def medication_tip():
    return " Remember to take your medication at the same time each day for best results."


def symptom_tip(note):
    note_lower = note.lower()
    if "headache" in note_lower:
        return " Tip: Stay hydrated and rest. If headaches persist, consider consulting a doctor."
    elif "cough" in note_lower:
        return " Try warm fluids and honey. Visit a clinic if cough lasts more than a week."
    elif "fever" in note_lower:
        return " Monitor your temperature and stay hydrated. Seek care if it exceeds 102°F."
    else:
        return " Take care! Maintain a balanced diet and regular sleep routine."

# ---------------- CORE LOG FUNCTIONS ---------------- #


def log_fitness_activity():
    date = input("Enter date (DD-MM-YYYY): ")
    steps = int(input("Enter number of steps: "))
    exercise = input("Enter type of exercise: ")
    calories = float(input("Enter calories burned: "))

    with open(FITNESS_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, steps, exercise, calories])

    print(" Fitness activity saved.\n")
    print(fitness_tip(steps, calories), "\n")


def log_medication():
    date = input("Enter date (DD-MM-YYYY): ")
    med_name = input("Enter medication name: ")
    time = input("Enter time (e.g., 8:00 AM): ")

    with open(MEDICATION_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, med_name, time])

    print(" Medication reminder saved.\n")
    print(medication_tip(), "\n")


def log_symptom():
    date = input("Enter date (YYYY-MM-DD): ")
    symptom = input("Describe your symptom or health note: ")

    with open(SYMPTOM_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, symptom])

    print(" Symptom recorded.\n")
    print(symptom_tip(symptom), "\n")


def view_summary():
    print("\n========= HEALTH SUMMARY =========")

    print("\n Fitness Activities:")
    if os.path.exists(FITNESS_FILE):
        with open(FITNESS_FILE, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                print(f"{row[0]}: {row[1]} steps, {row[2]} ({row[3]} kcal)")
    else:
        print("No fitness records found.")

    print("\n Medication Reminders:")
    if os.path.exists(MEDICATION_FILE):
        with open(MEDICATION_FILE, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                print(f"{row[0]}: {row[1]} at {row[2]}")
    else:
        print("No medication records found.")

    print("\n Health Notes:")
    if os.path.exists(SYMPTOM_FILE):
        with open(SYMPTOM_FILE, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                print(f"{row[0]}: {row[1]}")
    else:
        print("No health notes found.")

    print("=================================\n")


def main():
    initialize_files()

    while True:
        print("---------------------------------")
        print("   HEALTHY LIFE TRACKER")
        print("---------------------------------")
        print("1. Log Fitness Activity")
        print("2. Log Medication Reminder")
        print("3. Record Symptoms/Notes")
        print("4. View Health Summary")
        print("5. Exit")
        print("---------------------------------")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            log_fitness_activity()
        elif choice == '2':
            log_medication()
        elif choice == '3':
            log_symptom()
        elif choice == '4':
            view_summary()
        elif choice == '5':
            print(" Thank you for using HealthyLife Tracker!")
            break
        else:
            print(" Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
