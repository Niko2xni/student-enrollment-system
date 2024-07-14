import customtkinter as ctk


class TransfereeProgram(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.degreeValue = ctk.StringVar()
        self.programValue = ctk.StringVar()
        self.yearValue = ctk.StringVar()

        back_btn = ctk.CTkButton(self, text="Back", font=("verdana", 16, "bold"), 
                    command=lambda: controller.return_home("TransfereeProgram"))
        back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

        header_lbl = ctk.CTkLabel(self, text="Transferee Application Form", font=("verdana", 25, "bold"))
        header_lbl.pack(pady=20)

        department_lbl = ctk.CTkLabel(self, text="College Degree", font=("verdana", 20))
        department_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

        degree_choice = ctk.CTkComboBox(self, values=["College of Computer Studies"], width=200, 
                        font=("verdana", 12), variable=self.degreeValue)
        degree_choice.set("")
        degree_choice.pack(anchor='nw', padx=100, pady=(10, 10))

        program_lbl = ctk.CTkLabel(self, text="College Program", font=("verdana", 20))
        program_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

        program_choice = ctk.CTkComboBox(self, values=["Information Technology", "Computer Science",
                        "Computer Engineering", "Information Systems"], width=200, 
                        font=("verdana", 12), variable=self.programValue)
        program_choice.set("")
        program_choice.pack(anchor='nw', padx=100, pady=(10, 10))

        year_lbl = ctk.CTkLabel(self, text="Year Level", font=("verdana", 20))
        year_lbl.pack(anchor='nw', padx=60, pady=(10, 10))

        year_choice = ctk.CTkComboBox(self, values=["1st Year 2nd Sem", "2nd Year 1st Sem", 
                        "2nd Year 2nd Sem", "3rd Year 1st Sem", "3rd Year 2nd Sem", 
                        "4th Year 1st Sem", "4th Year 2nd Sem"], width=200, font=("verdana", 12), 
                        variable=self.yearValue)
        year_choice.set("")
        year_choice.pack(anchor='nw', padx=100, pady=(10, 0))

        proceed_btn = ctk.CTkButton(self, text="Proceed", font=("verdana", 16, "bold"),
                        command=lambda: controller.proceed_to_profile("TransfereeProgram"))
        proceed_btn.place(x=450, y=410)


class TransfereeProfile(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)

        back_btn = ctk.CTkButton(self, text="Back", font=("verdana", 16, "bold"), 
                    command=lambda: controller.show_frame("TransfereeProgram"))
        back_btn.place(x=20, y=20)

        header_lbl = ctk.CTkLabel(self, text="Transferee Application Form", font=("verdana", 25, "bold"))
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

        self.FnameValue = ctk.StringVar()
        self.MnameValue = ctk.StringVar()
        self.LnameValue = ctk.StringVar()
        self.addressValue = ctk.StringVar()
        self.prevschoolValue = ctk.StringVar()
        self.prevgwaValue = ctk.StringVar()
        self.numValue = ctk.StringVar()
        self.birthValue = ctk.StringVar()
        self.genderValue = ctk.StringVar()
        self.emailValue = ctk.StringVar()

        self.FnameInput = ctk.CTkEntry(self, textvariable=self.FnameValue)
        self.FnameInput.place(x=190, y=130)

        self.MnameInput = ctk.CTkEntry(self, textvariable=self.MnameValue)
        self.MnameInput.place(x=190, y=180)

        self.LnameInput = ctk.CTkEntry(self, textvariable=self.LnameValue)
        self.LnameInput.place(x=190, y=230)

        self.addressInput = ctk.CTkEntry(self, textvariable=self.addressValue)
        self.addressInput.place(x=190, y=330)

        self.prevschoolInput = ctk.CTkEntry(self, textvariable=self.prevschoolValue)
        self.prevschoolInput.place(x=190, y=380)

        self.prevgwaInput = ctk.CTkEntry(self, textvariable=self.prevgwaValue)
        self.prevgwaInput.place(x=190, y=430)

        self.numInput = ctk.CTkEntry(self, textvariable=self.numValue)
        self.numInput.place(x=480, y=130)

        self.birthInput = ctk.CTkEntry(self, textvariable=self.birthValue)
        self.birthInput.place(x=480, y=180)
        self.birthInput.insert(0, "mm/dd/yyyy")
        self.birthInput.bind("<1>", lambda event: controller.select_date(self.birthInput))

        genderInput = ctk.CTkComboBox(self, values=["Female", "Male"], width = 140, font=("verdana", 12), 
                            variable=self.genderValue)
        genderInput.place(x=190, y=280)

        self.emailInput = ctk.CTkEntry(self, textvariable=self.emailValue)
        self.emailInput.place(x=480, y=230)

        submit_btn = ctk.CTkButton(self, text="Proceed to payment", font=("verdana", 16, "bold"), 
                    command=lambda: controller.proceed_to_payment("TransfereeProfile"))
        submit_btn.place(x=450, y=410)