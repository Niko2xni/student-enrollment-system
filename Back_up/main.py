from tkinter import *
from tkinter.ttk import *
import openpyxl
from openpyxl import Workbook
import pathlib


# Function for centering the window
def CenterWindowToDisplay(screen: Tk, width: int, height: int):
    screen_width = screen.winfo_screenwidth()
    screen_height = screen.winfo_screenheight()
    x = int((screen_width/2) - (width/2))
    y = int((screen_height/2) - (height/2))

    return f"{width}x{height}+{x}+{y}"


def ShowFrame(frame):
    frame.tkraise()


root = Tk()
root.title("Student Enrollment Systems")
root.geometry(CenterWindowToDisplay(root, 700, 500))
root.resizable(False, False)
root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)

title_screen = Frame(root)
admission_screen = Frame(root)
freshmen_program = Frame(root)
transferee_program = Frame(root)
freshmen_profile = Frame(root)
transferee_profile = Frame(root)
freshmen_payment = Frame(root)
transferee_payment = Frame(root)
about_us = Frame(root)
display_records = Frame(root)

exec(open("admission_screen.py").read())
exec(open("freshmen_program.py").read())
exec(open("transferee_program.py").read())
exec(open("freshmen_profile.py").read())
exec(open("transferee_profile.py").read())
exec(open("freshmen_payment.py").read())
exec(open("transferee_payment.py").read())
exec(open("about_us.py").read())
exec(open("view_records.py").read())


for frame in (title_screen, admission_screen, freshmen_program, transferee_program, freshmen_profile,
                                    transferee_profile, freshmen_payment, transferee_payment, about_us, display_records):
    frame.grid(row=0, column=0, sticky='nsew')


file = pathlib.Path('data.xlsx')
if file.exists():
    pass
else:
    file = Workbook()
    sheet = file.active
    sheet['A1'] = "Type"
    sheet['B1'] = "Name"
    sheet['C1'] = "Gender"
    sheet['D1'] = "Email"
    sheet['E1'] = "Address"
    sheet['F1'] = "Contact"
    sheet['G1'] = "Date of Birth"
    sheet['H1'] = "Previous School"
    sheet['I1'] = "Previous GWA"
    sheet['J1'] = "Program"
    sheet['K1'] = "Year Level"
    file.save('data.xlsx')


#==========Title Screen Code==========
header_lbl = Label(title_screen, text="Student Enrollment System", font="verdana 25 bold")
header_lbl.pack(pady=40, expand=True)

admission_btn = Button(title_screen, text="Admission", font="verdana 20 bold", command=lambda: ShowFrame(admission_screen))
admission_btn.pack(pady=10)

view_records_btn = Button(title_screen, text="View Records", font="verdana 20 bold",
                          command=lambda: ShowFrame(display_records))
view_records_btn.pack(pady=10)

about_us_btn = Button(title_screen, text="About Us", font="verdana 20 bold", command=lambda: ShowFrame(about_us))
about_us_btn.pack(pady=10)

exit_btn = Button(title_screen, text="Exit", font="verdana 20 bold", command=root.destroy)
exit_btn.pack(pady=10)


ShowFrame(title_screen)

root.mainloop()