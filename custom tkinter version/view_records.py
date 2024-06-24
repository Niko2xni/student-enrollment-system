from tkinter import *
from tkinter.ttk import Treeview
import pandas as pd
import matplotlib.pyplot as plt
import openpyxl
from openpyxl import Workbook


def load_workbook():
    display = Toplevel(root)
    display.title("Display Records")
    display.geometry("700x500")
    display.resizable(True, True)

    file = openpyxl.load_workbook('data.xlsx')
    sheet = file.active

    list_values = list(sheet.values)
    cols = list_values[0]

    tree = Treeview(display, column=cols, show='headings')
    tree.pack(expand=True, fill='y')
    scrollbar = Scrollbar(display, orient="horizontal", command=tree.xview)
    tree.configure(xscrollcommand=scrollbar.set)
    scrollbar.pack(side="bottom", fill="x")

    for col_name in cols:
        tree.heading(col_name, text=col_name)

    for value_tuple in list_values[1:]:
        tree.insert('', END, values=value_tuple)


def load_matplotlib():
    df = pd.read_excel('data.xlsx')

    program_counts = df.groupby('Program').size()
    programs = program_counts.index
    student_counts = program_counts.values

    plt.bar(programs, student_counts, color='green')
    plt.xlabel("PROGRAMS OFFERED")
    plt.ylabel("Number of Enrollees")
    plt.title("Number of Enrollees Per Program")
    plt.xticks(rotation=0)

    plt.show()


back_btn = Button(display_records, text="Back", font="verdana 16 bold", command=lambda: ShowFrame(title_screen))
back_btn.pack(anchor='nw', padx=20, pady=(20, 0))

matplotlib_btn = Button(display_records, text="Display Matplotlib", font="verdana 20 bold",
                      command=load_matplotlib)
matplotlib_btn.pack(pady=(80, 40))

workbook_btn = Button(display_records, text="Display Workbook", font="verdana 20 bold",
                        command=load_workbook)
workbook_btn.pack(pady=(0, 20))