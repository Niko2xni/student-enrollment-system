import customtkinter as ctk


class ViewRecord(ctk.CTkFrame):
    def __init__(self, parent, controller):
        ctk.CTkFrame.__init__(self, parent)
        self.controller = controller

        back_btn = ctk.CTkButton(self, text="Back", font=("verdana", 16, "bold"), 
                        command=lambda: controller.show_frame("TitleScreen"))
        back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

        matplotlib_btn = ctk.CTkButton(self, text="Display Matplotlib", font=("verdana", 20), 
                        width=160, height=50)
        matplotlib_btn.pack(pady=(80, 40))

        workbook_btn = ctk.CTkButton(self, text="Display Workbook", font=("verdana", 20), 
                        width=160, height=50)
        workbook_btn.pack(pady=(0, 20))