from tkinter import *
from tkinter import messagebox


def f_submit():
    payment = f_payment_value.get()
    if payment == 0:
        messagebox.showerror("Error", "Please pay the reservation fee.")
    elif payment > 2500 or payment < 2500:
        messagebox.showerror("Error", "Please enter only the exact amount.")
    else:
        messagebox.showinfo("Application Success",
                            "Application completed. You are now enrolled")

        ShowFrame(title_screen)


f_payment_value = IntVar()

header_lbl = Label(freshmen_payment, text="Payment Screen", font="verdana 20 bold")
header_lbl.place(x=250, y=20)

payment_lbl = Label(freshmen_payment, text="Payment", font="verdana 18 bold")
payment_lbl.place(x=50, y=80)

reservation_lbl = Label(freshmen_payment, text="Reservation Fee", font="verdana 12 bold")
reservation_lbl.place(x=50, y=130)

reservation_amount = Label(freshmen_payment, text="P2,500", font="verdana 12 bold")
reservation_amount.place(x=250, y=130)

year_lbl = Label(freshmen_payment, text="Year/Semester", font="verdana 12 bold")
year_lbl.place(x=50, y=180)

year_selected_lbl = Label(freshmen_payment, text="1st Year 1st Sem", font="verdana 12 bold")
year_selected_lbl.place(x=250, y=180)

payment_lbl = Label(freshmen_payment, text="Payment", font="verdana 12 bold")
payment_lbl.place(x=50, y=230)

payment_input = Entry(freshmen_payment, textvariable=f_payment_value)
payment_input.place(x=250, y=230)

account_lbl = Label(freshmen_payment, text="Account Number", font="verdana 12 bold")
account_lbl.place(x=50, y=280)

account_number = Label(freshmen_payment, text="20240001", font="verdana 12 bold")
account_number.place(x=250, y=280)

submit_btn = Button(freshmen_payment, text="Submit", font="verdana 12 bold", command=f_submit)
submit_btn.place(x=580, y=450)