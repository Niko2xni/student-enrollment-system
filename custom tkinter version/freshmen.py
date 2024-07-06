import customtkinter as ctk


def input_collection(FreshmenProgram, FreshmenProfile):
    value = {
        "degree": FreshmenProgram.degree_choice,
        "program": FreshmenProgram.program_choice,
        "gender": FreshmenProfile.genderInput,
        "fname": FreshmenProfile.FnameInput,
        "mname": FreshmenProfile.MnameInput,
        "lname": FreshmenProfile.LnameInput,
        "address": FreshmenProfile.addressInput,
        "prevschool": FreshmenProfile.prevschoolInput,
        "prevgwa": FreshmenProfile.prevgwaInput,
        "num": FreshmenProfile.numInput,
        "birth": FreshmenProfile.birthInput,
        "email": FreshmenProfile.emailInput,
    }


class FreshmenProgram(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        back_btn = ctk.CTkButton(self, text="Back", font=("verdana", 16, "bold"), 
                    command=lambda: controller.return_home("FreshmenProgram", degree_choice, 
                    program_choice, None))
        back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

        header_lbl = ctk.CTkLabel(self, text="Freshmen Application Form", font=("verdana", 25, "bold"))
        header_lbl.pack(pady=20)

        department_lbl = ctk.CTkLabel(self, text="College Degree", font=("verdana", 20))
        department_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

        degree_choice = ctk.CTkComboBox(self, values=["College of Computer Studies"], width=200, 
                        font=("verdana", 12))
        degree_choice.set("")
        degree_choice.pack(anchor='nw', padx=100, pady=(10, 10))

        program_lbl = ctk.CTkLabel(self, text="College Program", font=("verdana", 20))
        program_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

        program_choice = ctk.CTkComboBox(self, values=["Information Technology", "Computer Science",
                            "Computer Engineering", "Information Systems"], width=200, 
                            font=("verdana", 12))
        program_choice.set("")
        program_choice.pack(anchor='nw', padx=100, pady=(10, 0))

        proceed_btn = ctk.CTkButton(self, text="Proceed", font=("verdana", 16, "bold"), 
                        command=lambda: controller.proceed("FreshmenProgram", degree_choice, 
                        program_choice, None))
        proceed_btn.place(x=450, y=410)


class FreshmenProfile(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        back_btn = ctk.CTkButton(self, text="Back", font=("verdana", 16, "bold"), 
                    command=lambda: controller.show_frame("FreshmenProgram"))
        back_btn.place(x=20, y=20)

        header_lbl = ctk.CTkLabel(self, text="Freshmen Application Form", font=("verdana", 25, "bold"))
        header_lbl.place(x=200, y=20)

        profile_lbl = ctk.CTkLabel(self, text="Profile", font=("verdana", 20))
        profile_lbl.place(x=20, y=70)

        fname_lbl = ctk.CTkLabel(self, text="First Name", font=("verdana", 16))
        fname_lbl.place(x=50, y=130)

        mname_lbl = ctk.CTkLabel(self, text="Middle Name", font=("verdana", 16))
        mname_lbl.place(x=50, y=180)

        lname_lbl = ctk.CTkLabel(self, text="Last Name", font=("verdana", 16))
        lname_lbl.place(x=50, y=230)

        gender_lbl = ctk.CTkLabel(self, text="Gender", font=("verdana", 16))
        gender_lbl.place(x=50, y=280)

        address_lbl = ctk.CTkLabel(self, text="Address", font=("verdana", 16))
        address_lbl.place(x=50, y=330)

        prevschool_lbl = ctk.CTkLabel(self, text="Previous School", font=("verdana", 16))
        prevschool_lbl.place(x=50, y=380)

        prevgwa_lbl = ctk.CTkLabel(self, text="Previous GWA", font=("verdana", 16))
        prevgwa_lbl.place(x=50, y=430)

        contact_gwa = ctk.CTkLabel(self, text="Contact", font=("verdana", 16))
        contact_gwa.place(x=350, y=130)

        dob_lbl = ctk.CTkLabel(self, text="Date of Birth", font=("verdana", 16))
        dob_lbl.place(x=350, y=180)

        email_lbl = ctk.CTkLabel(self, text="Email", font=("verdana", 16))
        email_lbl.place(x=350, y=230)

        FnameValue = ctk.StringVar()
        MnameValue = ctk.StringVar()
        LnameValue = ctk.StringVar()
        addressValue = ctk.StringVar()
        prevschoolValue = ctk.StringVar()
        prevgwaValue = ctk.IntVar()
        numValue = ctk.IntVar()
        emailValue = ctk.StringVar()

        FnameInput = ctk.CTkEntry(self, textvariable=FnameValue)
        FnameInput.place(x=190, y=130)

        MnameInput = ctk.CTkEntry(self, textvariable=MnameValue)
        MnameInput.place(x=190, y=180)

        LnameInput = ctk.CTkEntry(self, textvariable=LnameValue)
        LnameInput.place(x=190, y=230)

        addressInput = ctk.CTkEntry(self, textvariable=addressValue)
        addressInput.place(x=190, y=330)

        prevschoolInput = ctk.CTkEntry(self, textvariable=prevschoolValue)
        prevschoolInput.place(x=190, y=380)

        prevgwaInput = ctk.CTkEntry(self, textvariable=prevgwaValue)
        prevgwaInput.place(x=190, y=430)

        numInput = ctk.CTkEntry(self, textvariable=numValue)
        numInput.place(x=480, y=130)

        birthInput = ctk.CTkEntry(self)
        birthInput.place(x=480, y=180)
        birthInput.insert(0, "mm/dd/yyyy")
        birthInput.bind("<1>", lambda event: controller.select_date(birthInput))

        genderInput = ctk.CTkComboBox(self, values=["Female", "Male"], width=140, font=("verdana", 12))
        genderInput.place(x=190, y=280)

        emailInput = ctk.CTkEntry(self, textvariable=emailValue)
        emailInput.place(x=480, y=230)

        submit_btn = ctk.CTkButton(self, text="Proceed to payment", font=("verdana", 16, "bold"), 
                        command=lambda: controller.show_frame("FreshmenPayment"))
        submit_btn.place(x=450, y=410)