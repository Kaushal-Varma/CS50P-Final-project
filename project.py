#DECISION ENGINE FOR STUDENTS PYTHON PROJECT

from tabulate import tabulate

def main():
    print("\n" + '=' * 45)
    print("     DECISION ENGINE FOR STUDENTS")
    print("=" * 45)

    while True:
        print("\n What do you need help deciding?? ")
        print("1. Should I bunk tomorrow?\n2. Should I go out today?")
        print("3. Should I study now or rest?")
        print("4. Should I pull an all nighter?")
        print('5. Exit')

        choice = int(input("\nEnter your choice: "))

        match choice:
            case 1: bunk_decision()
            case 2: go_out_decision()
            case 3: study_or_rest_decision()
            case 4: all_nighter_decision()
            case 5:
                print("\nGood choice. Survive the semester!")
                break
            case _: print("\nInvalid choice. Try Again.")

#############################

def decide_bunk(attendance, exam_soon, pending_work):
    if attendance < 75 or exam_soon == "Yes" or pending_work >= 3:
        return "NO", "Attendance or academic pressure is too high."
    if attendance >= 85 and exam_soon == "No" and pending_work <= 1:
        return "YES", "Attendance is safe and pending work is low."
    return "RISKY", "Think carefully before skipping class."


def decide_go_out(pending_work, urgent_deadline, energy):
    if urgent_deadline == "Yes" or pending_work >= 4:
        return "NO", "You have too much pending work"
    if energy == "High" and pending_work <= 1:
        return "YES", "You have too much pending work"
    return "RISKY", "Go out only after managing your work"

def decide_study_or_rest(sleep_hours, energy, exam_soon):
    if sleep_hours < 5 and energy == "Low":
        return "REST", "You need proper rest"

    if exam_soon == "Yes":
        return "STUDY", "An examination or submission is approaching"

    return "BALANCED", "Take a short break and then study"

def decide_all_nighter(deadline, progress, exhaustion):
    if deadline == "No":
        return "NO", "There is no reason to stayawake all night"
    if progress >= 70 and exhaustion != "High":
        return "MAYBE", "Complete the remaining work without overexerting"
    return "NO", "Rest and protect your performance"

##################

def bunk_decision():
    attendance = get_number("Attendance percentage(0-100): ", float, 0, 100)
    exam_soon = get_yes_no("Important class or exam tomorrow? ")
    pending_work = get_number("Number of pending tasks: ", int)

    result = decide_bunk(attendance, exam_soon, pending_work)
    show_result("Should I bunk tomorrow?", result)

def go_out_decision():
    pending_work = get_number("Number of pending tasks: ", int)
    urgent_deadline = get_yes_no("Urgent deadline within 2 days? ")
    energy = get_level("Energy level")

    result = decide_go_out(pending_work,urgent_deadline,energy)
    show_result("Should I go out today? ", result)

def study_or_rest_decision():
    sleep_hours = get_number("Hours of sleep last night (0-24): ",float,0,24)
    energy = get_level("Energy level")
    exam_soon = get_yes_no("Exam or submission within 3 days? ")

    result = decide_study_or_rest(sleep_hours,energy,exam_soon)
    show_result("Should I study now or rest? ", result)

def all_nighter_decision():
    deadline = get_yes_no("Is your deadline tomorrow? ")
    progress = get_number("Percentage of work done (0-100): ", int,0,100)
    exhaustion = get_level("Exhaustion level")

    result = decide_all_nighter(deadline, progress, exhaustion)
    show_result("Should I pull an all nighter? ", result)

###########################

def get_number(prompt, numberType, min=0, max=None):
    while True:
        try:
            value = numberType(input(prompt))

            if value < min or (max is not None and value > max):
                print("Enter a value within the allowed range.")
            else:
                return value

        except ValueError:
            print("Enter a Valid number")

def get_yes_no(prompt):
    while True:
        answer = input(prompt + " (Yes/No) ").strip().lower()

        if answer in ['yes', 'y']:
            return "Yes"
        elif answer in ['no', 'n']:
            return 'No'

        print("Please enter Yes or No. ")

def get_level(prompt):
    while True:
        answer = input(prompt + " (Low/Medium/High): ").strip().capitalize()

        if answer in ['Low', 'Medium', 'High']:
            return answer

        print("Please enter low, medium or high. ")

def show_result(question, result):
    verdict, reason = result

    data = [["Question ", question], ["Verdict", verdict], ["Reason", reason]]

    print(f" \n {tabulate(data, headers=["Category","Decision"], tablefmt="grid")} ")

if __name__ == "__main__":
    main()
