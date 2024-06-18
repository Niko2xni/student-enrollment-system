from tkinter import *
from tkinter.ttk import Combobox
from tkcalendar import *
from tkinter import messagebox
import openpyxl
import re


def select_date(event):
    global cal, date_window
    date_window = Toplevel(root)
    date_window.grab_set()
    date_window.geometry('250x220')
    cal = Calendar(date_window, selectmode="day", date_pattern="mm/dd/y")
    cal.place(x=0, y=0)
    select_btn = Button(date_window, text="Select", command=t_grab_date)
    select_btn.place(x=80, y=190)


def t_grab_date():
    t_birthInput.delete(0, END)
    t_birthInput.insert(0, cal.get_date())
    date_window.destroy()


def t_ProceedPayment():
    for entry in [t_FnameInput, t_LnameInput, t_addressInput, t_prevschoolInput, t_prevgwaInput,
                  t_numInput, t_birthInput, t_emailInput]:
        if entry.get() == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return

    last = t_LnameValue.get()
    first = t_FnameValue.get()
    middle = t_MnameValue.get()
    full_name = f"{first} {middle} {last}"
    gender = t_genderInput.get()
    address = t_addressValue.get()
    program = t_program_choice.get()
    yrlevel = t_year_choice.get()
    birth = t_birthInput.get()
    prevschool = t_prevschoolValue.get()

    regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email = t_emailValue.get()

    if (re.fullmatch(regex, email)):
        pass
    else:
        messagebox.showerror("Error", "Invalid input. Please enter a valid email.")
        return


    try:
        contact = t_numValue.get()
        if len(str(contact)) != 10:
            messagebox.showerror("Error", "Contact number must be 10-digits")
            return
    except TypeError:
        messagebox.showerror("Error", "Invalid input. Only enter numbers (not starting with 0).")
        return


    try:
        prevgwa = t_prevgwaValue.get()
        if prevgwa > 5 or prevgwa < 1:
            messagebox.showerror("Error", "Invalid input. GWA only ranges from 1.00 - 5.00.")
            return
    except TypeError:
        messagebox.showerror("Error",
                             "Invalid input. Only enter numbers.")
        return


    file = openpyxl.load_workbook('data.xlsx')
    sheet = file.active
    row = sheet.max_row + 1
    sheet.cell(column=1, row=row, value="Transferee")
    sheet.cell(column=2, row=row, value=full_name)
    sheet.cell(column=3, row=row, value=gender)
    sheet.cell(column=4, row=row, value=email)
    sheet.cell(column=5, row=row, value=address)
    sheet.cell(column=6, row=row, value=contact)
    sheet.cell(column=7, row=row, value=birth)
    sheet.cell(column=8, row=row, value=prevschool)
    sheet.cell(column=9, row=row, value=prevgwa)
    sheet.cell(column=10, row=row, value=program)
    sheet.cell(column=11, row=row, value=yrlevel)
    file.save('data.xlsx')

    messagebox.showinfo("Confirmed Application",
                        "Your application is now being processed. Redirecting you to Payment screen.")

    ShowFrame(transferee_payment)

    t_year_selected_lbl.config(text=yrlevel)


back_btn = Button(transferee_profile, text="Back", font="verdana 16 bold", command=lambda: ShowFrame(transferee_program))
back_btn.place(x=20, y=20)

header_lbl = Label(transferee_profile, text="Transferee Application Form", font="times 20 bold")
header_lbl.place(x=200, y=20)

profile_lbl = Label(transferee_profile, text="Profile", font="times 15 bold")
profile_lbl.place(x=20, y=70)

fname_lbl = Label(transferee_profile, text="First Name", font="times 12 bold")
fname_lbl.place(x=50, y=130)

mname_lbl = Label(transferee_profile, text="Middle Name", font="times 12 bold")
mname_lbl.place(x=50, y=180)

lname_lbl = Label(transferee_profile, text="Last Name", font="times 12 bold")
lname_lbl.place(x=50, y=230)

gender_lbl = Label(transferee_profile, text="Gender", font="times 12 bold")
gender_lbl.place(x=50, y=280)

address_lbl = Label(transferee_profile, text="Address", font="times 12 bold")
address_lbl.place(x=50, y=330)

prevschool_lbl = Label(transferee_profile, text="Previous School", font="times 12 bold")
prevschool_lbl.place(x=50, y=380)

prevgwa_lbl = Label(transferee_profile, text="Previous GWA", font="times 12 bold")
prevgwa_lbl.place(x=50, y=430)

contact_gwa = Label(transferee_profile, text="Contact", font="times 12 bold")
contact_gwa.place(x=350, y=130)

dob_lbl = Label(transferee_profile, text="Date of Birth", font="times 12 bold")
dob_lbl.place(x=350, y=180)

email_lbl = Label(transferee_profile, text="Email", font="times 12 bold")
email_lbl.place(x=350, y=230)

t_FnameValue = StringVar()
t_MnameValue = StringVar()
t_LnameValue = StringVar()
t_addressValue = StringVar()
t_prevschoolValue = StringVar()
t_prevgwaValue = IntVar()
t_numValue = IntVar()
t_emailValue = StringVar()

t_FnameInput = Entry(transferee_profile, textvariable=t_FnameValue)
t_FnameInput.place(x=180, y=130)
t_MnameInput = Entry(transferee_profile, textvariable=t_MnameValue)
t_MnameInput.place(x=180, y=180)
t_LnameInput = Entry(transferee_profile, textvariable=t_LnameValue)
t_LnameInput.place(x=180, y=230)

t_addressInput = Entry(transferee_profile, textvariable=t_addressValue)
t_addressInput.place(x=180, y=330)

t_prevschoolInput = Entry(transferee_profile, textvariable=t_prevschoolValue)
t_prevschoolInput.place(x=180, y=380)

t_prevgwaInput = Entry(transferee_profile, textvariable=t_prevgwaValue)
t_prevgwaInput.place(x=180, y=430)

t_numInput = Entry(transferee_profile, textvariable=t_numValue)
t_numInput.place(x=470, y=130)

t_birthInput = Entry(transferee_profile)
t_birthInput.place(x=470, y=180)
t_birthInput.insert(0, "mm/dd/yyyy")
t_birthInput.bind("<1>", select_date)

t_genderInput = Combobox(transferee_profile, values=["Female", "Male"], width = 17)
t_genderInput.place(x=180, y=280)

t_emailInput = Entry(transferee_profile, textvariable=t_emailValue)
t_emailInput.place(x=470, y=230)

submit_btn = Button(transferee_profile, text="Proceed to payment", font="verdana 16 bold", command=t_ProceedPayment)
submit_btn.place(x=360, y=420)