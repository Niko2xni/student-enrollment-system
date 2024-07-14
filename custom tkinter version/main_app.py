import customtkinter as ctk
import re
import tkinter as tk
import tkcalendar as tkc
import sqlite3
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

        
    def CenterWindowToDisplay(self, screen: ctk.CTk, width: int, height: int):
        screen_width = screen.winfo_screenwidth()
        screen_height = screen.winfo_screenheight()
        x = int((screen_width/2) - (width/2))
        y = int((screen_height/2) - (height/2))

        return f"{width}x{height}+{x}+{y}"
    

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


    def clearEntries(self, name):
        prog = None
        prof = None

        if name == "FreshmenProgram":
            prog = self.frames["FreshmenProgram"]
            prof = self.frames["FreshmenProfile"]

        elif name == "TransfereeProgram":
            prog = self.frames["TransfereeProgram"]
            prof = self.frames["TransfereeProfile"]

        for entry in [prog.degreeValue, prog.programValue, prog.yearValue, prof.genderValue]:
                if entry.get() != "":
                    entry.set("")

        for entry in [prof.FnameInput, prof.MnameInput, prof.LnameInput, prof.addressInput, 
                        prof.prevschoolInput, prof.prevgwaInput, prof.numInput, 
                        prof.birthInput, prof.emailInput]:
                if entry.get() != "":
                    entry.delete(0, ctk.END)

    
    def return_home(self, name):
        ask = messagebox.askquestion('Return to Admission Screen', "Do you really want to go back? Your inputted data will be erased.")
        if ask == "yes":
            self.clearEntries(name)
            self.show_frame("AdmissionScreen")
        else:
            return
            

    def proceed_to_profile(self, name):
        prog = None

        if name == "FreshmenProgram":
            prog = self.frames["FreshmenProgram"]

        elif name == "TransfereeProgram":
            prog = self.frames["TransfereeProgram"]

        for entry in [prog.degreeValue] and [prog.programValue] and [prog.yearValue]:
                if entry.get() == "":
                    messagebox.showerror("Error", "Please fill in all the required fields.")
                    return
                else:
                    self.show_frame("TransfereeProfile")


    def proceed_to_payment(self, name):
        prof = None
        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if name == "FreshmenProfile":
            prof = self.frames["FreshmenProfile"]
            
        elif name == "TransfereeProfile":
            prof = self.frames["TransfereeProfile"]

        for entry in [prof.FnameInput, prof.MnameInput, prof.LnameInput, prof.addressInput, 
                        prof.prevschoolInput, prof.prevgwaInput, prof.numInput, 
                        prof.birthInput, prof.emailInput]:
            if entry.get() == "":
                messagebox.showerror("Error", "Please fill in all the required fields.")
                return
                
        if prof.genderValue == "":
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return
            
        self.first = prof.FnameValue.get()
        self.middle = prof.MnameValue.get()
        self.last = prof.LnameValue.get()
        self.address = prof.addressValue.get()
        self.prevschool = prof.prevschoolValue.get()
        self.prevgwa = prof.prevgwaValue.get()
        self.contact = prof.numValue.get()
        self.bday = prof.birthValue.get()
        self.gender = prof.genderValue.get()
        self.email = prof.emailValue.get()

        try:
            float(self.prevgwa)
            prevgwa = float(self.prevgwa)
            if prevgwa > 100:
                messagebox.showerror("Error", "General Weighted Average must not exceed 100.")
                return
            elif prevgwa < 0:
                messagebox.showerror("Error", "General Weighted Average cannot be below 0.")
                return
        except ValueError:
            messagebox.showerror("Error", "Invalid General Weighted Average. Only enter numbers.")
            return
            
        try:
            int(self.contact)
            contact = len(self.contact)
            if contact != 11:
                messagebox.showerror("Error", "Contact number must be 11-digits")
                return
        except ValueError:
            messagebox.showerror("Error", "Invalid Contact Number. Only enter numbers.")
            return
            
        if (re.fullmatch(email_pattern, self.email)):
            pass
        else:
            messagebox.showerror("Error", "Invalid email. Please enter a valid email.")
            return
            
        self.recordInformation(name)
        messagebox.showinfo("Registration Success", "Thank you for registering. You may now proceed to payment.")
        self.show_frame("TitleScreen")


    def recordInformation(self, name):
        fprog = self.frames["FreshmenProgram"]
        fprof = self.frames["FreshmenProfile"]
        tprog = self.frames["TransfereeProgram"]
        tprof = self.frames["TransfereeProfile"]

        prog = None
        prof = None

        if name == "FreshmenProfile":
            prog = fprog
            prof = fprof
        elif name == "TransfereeProfile":
            prog = tprog
            prof = tprof

        first = prof.FnameValue.get()
        middle = prof.MnameValue.get()
        last = prof.LnameValue.get()
        address = prof.addressValue.get()
        prevschool = prof.prevschoolValue.get()
        prevgwa = prof.prevgwaValue.get()
        contact = prof.numValue.get()
        bday = prof.birthValue.get()
        gender = prof.genderValue.get()
        email = prof.emailValue.get()
        yearlvl = prog.yearValue.get()
        degree = prog.degreeValue.get()
        program = prog.programValue.get()

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO StudentProfile (
                       FirstName, MiddleName, LastName, Address, PreviousSchool, PreviousGWA, 
                       ContactNumber, Birthday, Gender, Email) 
                       VALUES (
                       :fname, :mname, :lname, :address, :school, :gwa, :contact, :bday, 
                       :gender, :email)""", {
                       'fname': first, 'mname': middle, 
                       'lname': last, 'address': address, 'school': prevschool, 
                       'gwa': prevgwa, 'contact': contact, 'bday': bday, 
                       'gender': gender, 'email': email})
        
        cursor.execute("""INSERT INTO StudentProgram (
                       YearLevel, Degree, Program) VALUES (
                       :yearlvl, :degree, :program)""", {
                       'yearlvl': yearlvl, 'degree': degree, 
                       'program': program  
                       })
        conn.commit()
        conn.close()


def connectToDatabase():
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS StudentProfile(
                       ID INTEGER PRIMARY KEY AUTOINCREMENT,
                       FirstName TEXT,
                       MiddleName TEXT,
                       LastName TEXT,
                       Address TEXT,
                       PreviousSchool TEXT,
                       PreviousGWA REAL,
                       ContactNumber INTEGER,
                       Birthday TEXT,
                       Gender TEXT,
                       Email TEXT)""")
        
        cursor.execute("""CREATE TABLE IF NOT EXISTS StudentProgram(
                       YearLevel TEXT,
                       Degree TEXT,
                       Program TEXT)""")
        
        conn.commit()
        conn.close


if __name__ == "__main__":
    connectToDatabase()
    app = MainApplication()
    app.mainloop()
    