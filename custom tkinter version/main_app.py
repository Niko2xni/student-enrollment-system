import customtkinter as ctk
import tkinter as tk
import tkcalendar as tkc
from tkinter import messagebox
from title import TitleScreen
from admission import AdmissionScreen
from about import AboutUs
from record import ViewRecord
from freshmen import FreshmenProgram, FreshmenProfile
from transferee import TransfereeProgram, TransfereeProfile
from payment import FreshmenPayment, TransfereePayment


class MainApplication(ctk.CTk):
    def __init__(self):
        ctk.CTk.__init__(self)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.title("Student Enrollment System")
        self.geometry(self.CenterWindowToDisplay(self, 700, 500))
        self.resizable(False, False)

        container = ctk.CTkFrame(self)
        container.pack(fill="both", expand=True)
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

        self.frames = {}

        for F in (TitleScreen, AdmissionScreen, AboutUs, ViewRecord, FreshmenProgram, FreshmenProfile, 
                  TransfereeProgram, TransfereeProfile, FreshmenPayment, TransfereePayment):
            page_name = F.__name__
            frame = F(container, self)
            self.frames[page_name] = frame

            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("TitleScreen")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

    def select_date(self, event):
        self.date_window = ctk.CTkToplevel(self)
        self.date_window.title("Calendar")
        self.date_window.grab_set()
        self.date_window.geometry(self.CenterWindowToDisplay(self, 250, 220))
        self.cal = tkc.Calendar(self.date_window, selectmode="day", date_pattern="mm/dd/y")
        self.cal.place(x=0, y=0)
        select_btn = ctk.CTkButton(self.date_window, text="Select", command=self.grab_date)
        select_btn.place(x=55, y=190)

    def grab_date(self, dob):
        dob.delete(0, tk.END)
        dob.insert(0, self.cal.get_date())
        self.date_window.destroy()

    def CenterWindowToDisplay(self, screen: ctk.CTk, width: int, height: int):
        screen_width = screen.winfo_screenwidth()
        screen_height = screen.winfo_screenheight()
        x = int((screen_width/2) - (width/2))
        y = int((screen_height/2) - (height/2))

        return f"{width}x{height}+{x}+{y}"
    
    def proceed(self, name, var1, var2, var3):
        if name == "FreshmenProgram":
            for entry in [var1] and [var2]:
                if entry.get() == "":
                    messagebox.showerror("Error", "Please fill in all the required fields.")
                    return
                else:
                    self.show_frame("FreshmenProfile")

        elif name == "TransfereeProgram":
            for entry in [var1] and [var2] and [var3]:
                if entry.get() == "":
                    messagebox.showerror("Error", "Please fill in all the required fields.")
                    return
                else:
                    self.show_frame("TransfereeProfile")

    def return_home(self, name, var1, var2, var3):
        ask = messagebox.askquestion('Return to Admission Screen', 'Do you really want to go back? Your inputted data will be erased.')
        if name == "FreshmenProgram":
            if ask == "yes":
                for entry in [var1, var2]:
                    if entry.get() != "":
                        entry.set("")

                self.show_frame("AdmissionScreen")

            else:
                return
            
        elif name == "TransfereeProgram":
            if ask == "yes":
                for entry in [var1, var2, var3]:
                    if entry.get() != "":
                        entry.set("")

                self.show_frame("AdmissionScreen")

            else:
                return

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


if __name__ == "__main__":
    app = MainApplication()
    app.mainloop()