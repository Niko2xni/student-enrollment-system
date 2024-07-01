import customtkinter as ctk


class FreshmenPayment(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        payment_value = ctk.IntVar()

        header_lbl = ctk.CTkLabel(self, text="Payment Screen", font=("verdana", 25, "bold"))
        header_lbl.place(x=250, y=20)

        payment_lbl = ctk.CTkLabel(self, text="Payment", font=("verdana", 20))
        payment_lbl.place(x=50, y=80)

        reservation_lbl = ctk.CTkLabel(self, text="Reservation Fee", font=("verdana", 16))
        reservation_lbl.place(x=50, y=130)

        reservation_amount = ctk.CTkLabel(self, text="P2,500", font=("verdana", 16))
        reservation_amount.place(x=250, y=130)

        year_lbl = ctk.CTkLabel(self, text="Year/Semester", font=("verdana", 16))
        year_lbl.place(x=50, y=180)

        year_selected_lbl = ctk.CTkLabel(self, text="1st Year 1st Sem", font=("verdana", 16))
        year_selected_lbl.place(x=250, y=180)

        payment_lbl = ctk.CTkLabel(self, text="Payment", font=("verdana", 16))
        payment_lbl.place(x=50, y=230)

        payment_input = ctk.CTkEntry(self, textvariable=payment_value)
        payment_input.place(x=250, y=230)

        account_lbl = ctk.CTkLabel(self, text="Account Number", font=("verdana", 16))
        account_lbl.place(x=50, y=280)

        account_number = ctk.CTkLabel(self, text="20240001", font=("verdana", 16))
        account_number.place(x=250, y=280)

        submit_btn = ctk.CTkButton(self, text="Submit", font=("verdana", 16), 
                    command=lambda: controller.show_frame("TitleScreen"))
        submit_btn.place(x=450, y=410)


class TransfereePayment(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        payment_value = ctk.IntVar()

        header_lbl = ctk.CTkLabel(self, text="Payment Screen", font=("verdana", 25, "bold"))
        header_lbl.place(x=250, y=20)

        payment_lbl = ctk.CTkLabel(self, text="Payment", font=("verdana", 20))
        payment_lbl.place(x=50, y=80)

        reservation_lbl = ctk.CTkLabel(self, text="Reservation Fee", font=("verdana", 16))
        reservation_lbl.place(x=50, y=130)

        reservation_amount = ctk.CTkLabel(self, text="P2,500", font=("verdana", 16))
        reservation_amount.place(x=250, y=130)

        year_lbl = ctk.CTkLabel(self, text="Year/Semester", font=("verdana", 16))
        year_lbl.place(x=50, y=180)

        t_year_selected_lbl = ctk.CTkLabel(self, text='', font=("verdana", 16))
        t_year_selected_lbl.place(x=250, y=180)

        payment_lbl = ctk.CTkLabel(self, text="Payment", font=("verdana", 16))
        payment_lbl.place(x=50, y=230)

        payment_input = ctk.CTkEntry(self, textvariable=payment_value)
        payment_input.place(x=250, y=230)

        account_lbl = ctk.CTkLabel(self, text="Account Number", font=("verdana", 16))
        account_lbl.place(x=50, y=280)

        account_number = ctk.CTkLabel(self, text="20240001", font=("verdana", 16))
        account_number.place(x=250, y=280)

        submit_btn = ctk.CTkButton(self, text="Submit", font=("verdana", 16), 
                    command=lambda: controller.show_frame("TitleScreen"))
        submit_btn.place(x=450, y=410)