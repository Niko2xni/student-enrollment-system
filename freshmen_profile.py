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
    select_btn = Button(date_window, text="Select", command=f_grab_date)
    select_btn.place(x=80, y=190)


def f_grab_date():
    f_birthInput.delete(0, END)
    f_birthInput.insert(0, cal.get_date())
    date_window.destroy()


def f_ProceedPayment():
    for entry in [f_FnameInput, f_LnameInput, f_addressInput, f_prevschoolInput, f_prevgwaInput,
                  f_numInput, f_birthInput, f_emailInput]:
        if entry.get() == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return

    last = f_LnameValue.get()
    first = f_FnameValue.get()
    middle = f_MnameValue.get()
    full_name = f"{first} {middle} {last}"
    gender = f_genderInput.get()
    address = f_addressValue.get()
    program = f_program_choice.get()
    birth = f_birthInput.get()
    prevschool = f_prevschoolValue.get()

    regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email = f_emailValue.get()

    if (re.fullmatch(regex, email)):
        pass
    else:
        messagebox.showerror("Error", "Invalid input. Please enter a valid email.")
        return


    try:
        contact = f_numValue.get()
        if len(str(contact)) != 10:
            messagebox.showerror("Error", "Contact number must be 10-digits")
            return
    except TypeError:
        messagebox.showerror("Error", "Invalid input. Only enter numbers (not starting with 0).")
        return


    try:
        prevgwa = f_prevgwaValue.get()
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
    sheet.cell(column=1, row=row, value="Freshmen")
    sheet.cell(column=2, row=row, value=full_name)
    sheet.cell(column=3, row=row, value=gender)
    sheet.cell(column=4, row=row, value=email)
    sheet.cell(column=5, row=row, value=address)
    sheet.cell(column=6, row=row, value=contact)
    sheet.cell(column=7, row=row, value=birth)
    sheet.cell(column=8, row=row, value=prevschool)
    sheet.cell(column=9, row=row, value=prevgwa)
    sheet.cell(column=10, row=row, value=program)
    sheet.cell(column=11, row=row, value='1st Year 1st Sem')
    file.save('data.xlsx')

    messagebox.showinfo("Confirmed Application",
                        "Your application is now being processed. Redirecting you to Payment screen.")

    ShowFrame(freshmen_payment)


back_btn = Button(freshmen_profile, text="Back", font="verdana 16 bold", command=lambda: ShowFrame(freshmen_program))
back_btn.place(x=20, y=20)

header_lbl = Label(freshmen_profile, text="Freshmen Application Form", font="times 20 bold")
header_lbl.place(x=200, y=20)

profile_lbl = Label(freshmen_profile, text="Profile", font="times 15 bold")
profile_lbl.place(x=20, y=70)

fname_lbl = Label(freshmen_profile, text="First Name", font="times 12 bold")
fname_lbl.place(x=50, y=130)

mname_lbl = Label(freshmen_profile, text="Middle Name", font="times 12 bold")
mname_lbl.place(x=50, y=180)

lname_lbl = Label(freshmen_profile, text="Last Name", font="times 12 bold")
lname_lbl.place(x=50, y=230)

gender_lbl = Label(freshmen_profile, text="Gender", font="times 12 bold")
gender_lbl.place(x=50, y=280)

address_lbl = Label(freshmen_profile, text="Address", font="times 12 bold")
address_lbl.place(x=50, y=330)

prevschool_lbl = Label(freshmen_profile, text="Previous School", font="times 12 bold")
prevschool_lbl.place(x=50, y=380)

prevgwa_lbl = Label(freshmen_profile, text="Previous GWA", font="times 12 bold")
prevgwa_lbl.place(x=50, y=430)

contact_gwa = Label(freshmen_profile, text="Contact", font="times 12 bold")
contact_gwa.place(x=350, y=130)

dob_lbl = Label(freshmen_profile, text="Date of Birth", font="times 12 bold")
dob_lbl.place(x=350, y=180)

email_lbl = Label(freshmen_profile, text="Email", font="times 12 bold")
email_lbl.place(x=350, y=230)

f_FnameValue = StringVar()
f_MnameValue = StringVar()
f_LnameValue = StringVar()
f_addressValue = StringVar()
f_prevschoolValue = StringVar()
f_prevgwaValue = IntVar()
f_numValue = IntVar()
f_emailValue = StringVar()

f_FnameInput = Entry(freshmen_profile, textvariable=f_FnameValue)
f_FnameInput.place(x=180, y=130)

f_MnameInput = Entry(freshmen_profile, textvariable=f_MnameValue)
f_MnameInput.place(x=180, y=180)

f_LnameInput = Entry(freshmen_profile, textvariable=f_LnameValue)
f_LnameInput.place(x=180, y=230)

f_addressInput = Entry(freshmen_profile, textvariable=f_addressValue)
f_addressInput.place(x=180, y=330)

f_prevschoolInput = Entry(freshmen_profile, textvariable=f_prevschoolValue)
f_prevschoolInput.place(x=180, y=380)

f_prevgwaInput = Entry(freshmen_profile, textvariable=f_prevgwaValue)
f_prevgwaInput.place(x=180, y=430)

f_numInput = Entry(freshmen_profile, textvariable=f_numValue)
f_numInput.place(x=470, y=130)

f_birthInput = Entry(freshmen_profile)
f_birthInput.place(x=470, y=180)
f_birthInput.insert(0, "mm/dd/yyyy")
f_birthInput.bind("<1>", select_date)

f_genderInput = Combobox(freshmen_profile, values=["Female", "Male"], width=17)
f_genderInput.place(x=180, y=280)

f_emailInput = Entry(freshmen_profile, textvariable=f_emailValue)
f_emailInput.place(x=470, y=230)

submit_btn = Button(freshmen_profile, text="Proceed to payment", font="verdana 16 bold", command=f_ProceedPayment)
submit_btn.place(x=360, y=420)