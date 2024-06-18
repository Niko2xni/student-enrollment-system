from tkinter import*
from tkinter.ttk import Combobox
from tkinter import messagebox


def f_proceed():
    for entry in [f_degree_choice]:
        if entry.get() == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return

    for entry in [f_program_choice]:
        if entry.get() == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return
        else:
            messagebox.showinfo("Program Selected", "Redirecting you to Profile Form.")
            ShowFrame(freshmen_profile)


def f_return_home():
    ask = messagebox.askquestion('Return to Admission Screen', 'Do you really want to go back? Your inputted data will be erased.')
    if ask == 'yes':
        f_degree_choice.set('')
        f_program_choice.set('')
        f_genderInput.set('')

        for entry in [f_FnameInput, f_MnameInput, f_LnameInput, f_addressInput, f_prevschoolInput, f_prevgwaInput,
                      f_numInput, f_birthInput, f_emailInput]:
            if entry.get() != "":
                entry.delete(0, END)

        ShowFrame(admission_screen)

    else:
        return


back_btn = Button(freshmen_program, text="Back", font="verdana 16 bold", command=f_return_home)
back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

header_lbl = Label(freshmen_program, text="Freshmen Application Form", font="verdana 25 bold")
header_lbl.pack(pady=20)

department_lbl = Label(freshmen_program, text="College Degree", font="verdana 16 bold")
department_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

f_degree_choice = Combobox(freshmen_program, values=["College of Computer Studies"], width=22, font="verdana 10 bold")
f_degree_choice.pack(anchor='nw', padx=100, pady=(10, 10))

program_lbl = Label(freshmen_program, text="College Program", font="verdana 16 bold")
program_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

f_program_choice = Combobox(freshmen_program, values=["Information Technology", "Computer Science",
                                    "Computer Engineering", "Information Systems"], width=22, font="verdana 10 bold")
f_program_choice.pack(anchor='nw', padx=100, pady=(10, 0))

proceed_btn = Button(freshmen_program, text="Proceed", font="verdana 16 bold",
                                command=f_proceed)
proceed_btn.place(x=480, y=420)