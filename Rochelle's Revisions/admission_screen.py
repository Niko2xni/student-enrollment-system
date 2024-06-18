from tkinter import *

back_btn = Button(admission_screen, text="Back", font="verdana 16 bold", command=lambda: ShowFrame(title_screen))
back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

header_lbl = Label(admission_screen, text="Admission", font="verdana 25 bold")
header_lbl.pack(pady=20)

header2_lbl = Label(admission_screen, text="Application Procedure:", font="verdana 16 bold")
header2_lbl.pack(anchor='nw', padx=20, pady=(10, 0))

freshman_btn = Button(admission_screen, text="Freshman", font="verdana 20 bold",
                      command=lambda: ShowFrame(freshmen_program))
freshman_btn.pack(pady=(40, 40))

transferee_btn = Button(admission_screen, text="Transferee", font="verdana 20 bold",
                        command=lambda: ShowFrame(transferee_program))
transferee_btn.pack(pady=(0, 20))
