import customtkinter as ctk


class TitleScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        header_lbl = ctk.CTkLabel(self, text="Student Enrollment System",
                    font=("verdana", 25, "bold"))
        header_lbl.pack(padx=40, expand=True)

        admission_btn = ctk.CTkButton(self, text="Admission",
                    font=("verdana", 20), width=160, height=50, 
                    command=lambda: controller.show_frame("AdmissionScreen"))
        admission_btn.pack(pady=10)

        view_records_btn = ctk.CTkButton(self, text="View Records",
                    font=("verdana", 20), width=160, height=50, 
                    command=lambda: controller.show_frame("ViewRecord"))
        view_records_btn.pack(pady=10)

        about_us_btn = ctk.CTkButton(self, text="About Us",
                    font=("verdana", 20), width=160, height=50, 
                    command=lambda: controller.show_frame("AboutUs"))
        about_us_btn.pack(pady=10)

        exit_btn = ctk.CTkButton(self, text="Exit",
                    font=("verdana", 20), width=160, height=50, command=controller.destroy)
        exit_btn.pack(pady=(10, 40))