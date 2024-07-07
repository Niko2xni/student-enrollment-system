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

        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)
        self.container.rowconfigure(0, weight=1)
        self.container.columnconfigure(0, weight=1)

        self.frames = {}

        for F in (TitleScreen, AdmissionScreen, AboutUs, ViewRecord, FreshmenProgram, FreshmenProfile, 
                  TransfereeProgram, TransfereeProfile, FreshmenPayment, TransfereePayment):
            page_name = F.__name__
            frame = F(self.container, self)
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
        select_btn = ctk.CTkButton(self.date_window, text="Select", command=lambda: 
                        self.grab_date(event))
        select_btn.place(x=55, y=190)

    def grab_date(self, dob):
        dob.delete(0, ctk.END)
        dob.insert(0, self.cal.get_date())
        self.date_window.destroy()

    def CenterWindowToDisplay(self, screen: ctk.CTk, width: int, height: int):
        screen_width = screen.winfo_screenwidth()
        screen_height = screen.winfo_screenheight()
        x = int((screen_width/2) - (width/2))
        y = int((screen_height/2) - (height/2))

        return f"{width}x{height}+{x}+{y}"
    
    def return_home(self, name):
        fprog = self.frames["FreshmenProgram"]
        fprof = self.frames["FreshmenProfile"]
        tprog = self.frames["TransfereeProgram"]
        tprof = self.frames["TransfereeProfile"]

        ask = messagebox.askquestion('Return to Admission Screen', 'Do you really want to go back? Your inputted data will be erased.')
        if name == "FreshmenProgram":
            if ask == "yes":
                for entry in [fprog.degreeValue, fprog.programValue, fprof.genderValue]:
                    if entry.get() != "":
                        entry.set("")

                for entry in [fprof.FnameInput, fprof.MnameInput, fprof.LnameInput, fprof.addressInput, 
                              fprof.prevschoolInput, fprof.prevgwaInput, fprof.numInput, 
                              fprof.birthInput, fprof.emailInput]:
                    if entry.get() != "":
                        entry.delete(0, ctk.END)

                self.show_frame("AdmissionScreen")

            else:
                return
            
        elif name == "TransfereeProgram":
            if ask == "yes":
                for entry in [tprog.degreeValue, tprog.programValue, tprog.yearValue, 
                            tprof.genderValue]:
                    if entry.get() != "":
                        entry.set("")

                for entry in [tprof.FnameInput, tprof.MnameInput, tprof.LnameInput, tprof.addressInput, 
                              tprof.prevschoolInput, tprof.prevgwaInput, tprof.numInput, 
                              tprof.birthInput, tprof.emailInput]:
                    if entry.get() != "":
                        entry.delete(0, ctk.END)

                self.show_frame("AdmissionScreen")

            else:
                return
            
    def proceed_to_profile(self, name):
        fprog = self.frames["FreshmenProgram"]
        tprog = self.frames["TransfereeProgram"]

        if name == "FreshmenProgram":
            for entry in [fprog.degreeValue] and [fprog.programValue]:
                if entry.get() == "":
                    messagebox.showerror("Error", "Please fill in all the required fields.")
                    return
                else:
                    self.show_frame("FreshmenProfile")

        elif name == "TransfereeProgram":
            for entry in [tprog.degreeValue] and [tprog.programValue] and [tprog.yearValue]:
                if entry.get() == "":
                    messagebox.showerror("Error", "Please fill in all the required fields.")
                    return
                else:
                    self.show_frame("TransfereeProfile")


if __name__ == "__main__":
    app = MainApplication()
    app.mainloop()