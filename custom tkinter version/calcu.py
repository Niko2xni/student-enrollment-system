import tkinter as tk


def calculate_gpa():
    total_subjects = int(entry_total_subjects.get())
    total_credit_units = 0
    total_grade_points = 0

    for i in range(total_subjects):
        credit_units = float(credit_entries[i].get())
        grade_points = float(grade_entries[i].get())
        total_credit_units += credit_units
        total_grade_points += credit_units * grade_points

    gpa = total_grade_points / total_credit_units
    result_label.config(text="Your GPA is: {:.2f}".format(gpa))


root = tk.Tk()
root.title("GPA Calculator")

label_total_subjects = tk.Label(root, text="Total Subjects:")
label_total_subjects.grid(row=0, column=0, padx=10, pady=5)
entry_total_subjects = tk.Entry(root)
entry_total_subjects.grid(row=0, column=1, padx=10, pady=5)

calculate_button = tk.Button(root, text="Calculate GPA", command=calculate_gpa)
calculate_button.grid(row=1, columnspan=2, padx=10, pady=5)

result_label = tk.Label(root, text="")
result_label.grid(row=2, columnspan=2, padx=10, pady=5)

credit_labels = []
grade_labels = []
credit_entries = []
grade_entries = []


def add_subject_fields():
    total_subjects = int(entry_total_subjects.get())

    for i in range(total_subjects):
        credit_label = tk.Label(root, text="Credit Units for Subject {}: ".format(i + 1))
        credit_label.grid(row=3 + i, column=0, padx=10, pady=5)
        credit_labels.append(credit_label)

        credit_entry = tk.Entry(root)
        credit_entry.grid(row=3 + i, column=1, padx=10, pady=5)
        credit_entries.append(credit_entry)

        grade_label = tk.Label(root, text="Grade Points for Subject {}: ".format(i + 1))
        grade_label.grid(row=3 + i + total_subjects, column=0, padx=10, pady=5)
        grade_labels.append(grade_label)

        grade_entry = tk.Entry(root)
        grade_entry.grid(row=3 + i + total_subjects, column=1, padx=10, pady=5)
        grade_entries.append(grade_entry)


add_subject_button = tk.Button(root, text="Add Subject Fields", command=add_subject_fields)
add_subject_button.grid(row=1, column=2, padx=10, pady=5)

root.mainloop()