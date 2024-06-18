from tkinter import *
from tkinter import messagebox


def t_submit():
    payment = t_payment_value.get()
    if payment == 0:
        messagebox.showerror("Error", "Please pay the reservation fee.")
    elif payment > 2500 or payment < 2500:
        messagebox.showerror("Error", "Please enter only the exact amount.")
    else:
        messagebox.showinfo("Application Success",
                            "Application completed. You are now enrolled")

        ShowFrame(title_screen)


t_payment_value = IntVar()

header_lbl = Label(transferee_payment, text="Payment Screen", font="verdana 20 bold")
header_lbl.place(x=250, y=20)

payment_lbl = Label(transferee_payment, text="Payment", font="verdana 18 bold")
payment_lbl.place(x=50, y=80)

reservation_lbl = Label(transferee_payment, text="Reservation Fee", font="verdana 12 bold")
reservation_lbl.place(x=50, y=130)

reservation_amount = Label(transferee_payment, text="P2,500", font="verdana 12 bold")
reservation_amount.place(x=250, y=130)

year_lbl = Label(transferee_payment, text="Year/Semester", font="verdana 12 bold")
year_lbl.place(x=50, y=180)

t_year_selected_lbl = Label(transferee_payment, text='', font="verdana 12 bold")
t_year_selected_lbl.place(x=250, y=180)

payment_lbl = Label(transferee_payment, text="Payment", font="verdana 12 bold")
payment_lbl.place(x=50, y=230)

payment_input = Entry(transferee_payment, textvariable=t_payment_value)
payment_input.place(x=250, y=230)

account_lbl = Label(transferee_payment, text="Account Number", font="verdana 12 bold")
account_lbl.place(x=50, y=280)

account_number = Label(transferee_payment, text="20240001", font="verdana 12 bold")
account_number.place(x=250, y=280)

submit_btn = Button(transferee_payment, text="Submit", font="verdana 12 bold", command=t_submit)
submit_btn.place(x=580, y=450)