import customtkinter as ctk


class AboutUs(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        back_btn = ctk.CTkButton(self, text="Back", font=("verdana", 16, "bold"), 
                    command=lambda: controller.show_frame("TitleScreen"))
        back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

        header_lbl = ctk.CTkLabel(self, text="About Us", font=("verdana", 25, "bold"))
        header_lbl.pack(pady=20)

        header2_lbl = ctk.CTkLabel(self, text="Created by:", font=("verdana", 20, "bold"))
        header2_lbl.pack(anchor='nw', padx=20, pady=(10, 0))

        nikolai_lbl = ctk.CTkLabel(self, text="Nikolai Ng", font=("verdana", 16, "bold"))
        nikolai_lbl.pack(padx=20, pady=(20, 0))

        rochelle_lbl = ctk.CTkLabel(self, text="Rochelle Ann Salucop", font=("verdana", 16, "bold"))
        rochelle_lbl.pack(padx=20, pady=(10, 0))

        jaybhie_lbl = ctk.CTkLabel(self, text="Jay Bhie Bite", font=("verdana", 16, "bold"))
        jaybhie_lbl.pack(padx=20, pady=(10, 0))

        gaius_lbl = ctk.CTkLabel(self, text="Gaius Ramos", font=("verdana", 16, "bold"))
        gaius_lbl.pack(padx=20, pady=(10, 0))



