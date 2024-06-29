import customtkinter as ctk


class AdmissionScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        back_btn = ctk.CTkButton(self, text="Back", font=("verdana", 16, "bold"), 
                    command=lambda: controller.show_frame("TitleScreen"))
        back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

        header_lbl = ctk.CTkLabel(self, text="Admission", font=("verdana", 25, "bold"))
        header_lbl.pack(pady=20)

        header2_lbl = ctk.CTkLabel(self, text="Application Procedure:", font=("verdana", 20, "bold"))
        header2_lbl.pack(anchor='nw', padx=20, pady=(10, 0))

        freshman_btn = ctk.CTkButton(self, text="Freshman", font=("verdana", 20), width=160, height=50, 
                        command=lambda: controller.show_frame("FreshmenProgram"))
        freshman_btn.pack(pady=(40, 40))

        transferee_btn = ctk.CTkButton(self, text="Transferee", font=("verdana", 20), 
                    width=160, height=50, command=lambda: controller.show_frame("TransfereeProgram"))
        transferee_btn.pack(pady=(0, 20))