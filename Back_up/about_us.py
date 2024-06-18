from tkinter import *

back_btn = Button(about_us, text="Back", font="verdana 16 bold", command=lambda: ShowFrame(title_screen))
back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

header_lbl = Label(about_us, text="About Us", font="verdana 25 bold")
header_lbl.pack(pady=20)

header2_lbl = Label(about_us, text="Created by:", font="verdana 16 bold")
header2_lbl.pack(anchor='nw', padx=20, pady=(10, 0))

gaius_lbl = Label(about_us, text="Gaius Ramos", font="verdana 12 bold")
gaius_lbl.pack(padx=20, pady=(10, 0))

jaybhie_lbl = Label(about_us, text="Jay Bhie Bite", font="verdana 12 bold")
jaybhie_lbl.pack(padx=20, pady=(10, 0))

nikolai_lbl = Label(about_us, text="Nikolai Ng", font="verdana 12 bold")
nikolai_lbl.pack(padx=20, pady=(10, 0))

rochelle_lbl = Label(about_us, text="Rochelle Ann Salucop", font="verdana 12 bold")
rochelle_lbl.pack(padx=20, pady=(10, 0))

