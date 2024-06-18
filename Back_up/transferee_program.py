from tkinter import*
from tkinter.ttk import Combobox
from tkinter import messagebox


def t_proceed():
    for entry in [t_degree_choice]:
        if entry.get() == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return

    for entry in [t_program_choice]:
        if entry.get() == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return

    for entry in [t_year_choice]:
        if entry.get() == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return
        else:
            messagebox.showinfo("Program Selected", "Redirecting you to Profile Form.")
            ShowFrame(transferee_profile)


def t_return_home():
    ask = messagebox.askquestion('Return to Admission Screen', 'Do you really want to go back? Your inputted data will be erased.')
    if ask == 'yes':
        t_degree_choice.set('')
        t_program_choice.set('')
        t_year_choice.set('')
        t_genderInput.set('')

        for entry in [t_FnameInput, t_MnameInput, t_LnameInput, t_addressInput, t_prevschoolInput, t_prevgwaInput,
                      t_numInput, t_birthInput, t_emailInput]:
            if entry.get() != "":
                entry.delete(0, END)

        ShowFrame(admission_screen)

    else:
        return


back_btn = Button(transferee_program, text="Back", font="verdana 16 bold", command=t_return_home)
back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

header_lbl = Label(transferee_program, text="Transferee Application Form", font="verdana 25 bold")
header_lbl.pack(pady=20)

department_lbl = Label(transferee_program, text="College Degree", font="verdana 16 bold")
department_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

t_degree_choice = Combobox(transferee_program, values=["College of Computer Studies"], width=22, font="verdana 10 bold")
t_degree_choice.pack(anchor='nw', padx=100, pady=(10, 10))

program_lbl = Label(transferee_program, text="College Program", font="verdana 16 bold")
program_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

t_program_choice = Combobox(transferee_program, values=["Information Technology", "Computer Science",
                                    "Computer Engineering", "Information Systems"], width=22, font="verdana 10 bold")
t_program_choice.pack(anchor='nw', padx=100, pady=(10, 0))

year_lbl = Label(transferee_program, text="Year Level", font="verdana 16 bold")
year_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

t_year_choice = Combobox(transferee_program, values=["1st Year 2nd Sem", "2nd Year 1st Sem", "2nd Year 2nd Sem",
                                    "3rd Year 1st Sem", "3rd Year 2nd Sem", "4th Year 1st Sem", "4th Year 2nd Sem"],
                                    width=22, font="verdana 10 bold")
t_year_choice.pack(anchor='nw', padx=100, pady=(10, 0))

proceed_btn = Button(transferee_program, text="Proceed", font="verdana 16 bold",
                                command=t_proceed)
proceed_btn.place(x=400, y=420)