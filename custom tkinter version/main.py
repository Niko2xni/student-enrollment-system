import customtkinter

# Function for centering the window
def CenterWindowToDisplay(screen: customtkinter.CTk, width: int, height: int):
    screen_width = screen.winfo_screenwidth()
    screen_height = screen.winfo_screenheight()
    x = int((screen_width/2) - (width/2))
    y = int((screen_height/2) - (height/2))

    return f"{width}x{height}+{x}+{y}"

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")

root = customtkinter.CTk()
root.title("Student Enrollment System")
root.geometry(CenterWindowToDisplay(root, 700, 500))
root.resizable(False, False)

title_screen = customtkinter.CTkFrame(root)
title_screen.pack(padx=40, pady=20, fill="both", expand=True)

header_lbl = customtkinter.CTkLabel(title_screen, text="Student Enrollment System",
             font=("verdana", 25, "bold"))
header_lbl.pack(padx=40, expand=True)

admission_btn = customtkinter.CTkButton(title_screen, text="Admission",
             font=("verdana", 20), width=160, height=50)
admission_btn.pack(pady=10)

view_records_btn = customtkinter.CTkButton(title_screen, text="View Records",
             font=("verdana", 20), width=160, height=50)
view_records_btn.pack(pady=10)

about_us_btn = customtkinter.CTkButton(title_screen, text="About Us",
             font=("verdana", 20), width=160, height=50)
about_us_btn.pack(pady=10)

exit_btn = customtkinter.CTkButton(title_screen, text="Exit",
             font=("verdana", 20), width=160, height=50)
exit_btn.pack(pady=(10, 40))

root.mainloop()