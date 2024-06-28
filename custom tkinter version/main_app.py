import customtkinter as ctk
from title_screen import TitleScreen
from view_records import ViewRecords

# Function for centering the window
def CenterWindowToDisplay(screen: ctk.CTk, width: int, height: int):
    screen_width = screen.winfo_screenwidth()
    screen_height = screen.winfo_screenheight()
    x = int((screen_width/2) - (width/2))
    y = int((screen_height/2) - (height/2))

    return f"{width}x{height}+{x}+{y}"


class MainApplication(ctk.CTk):
    def __init__(self, *args, **kwargs):
        ctk.CTk.__init__(self, *args, **kwargs)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.title("Student Enrollment System")
        self.geometry(CenterWindowToDisplay(self, 700, 500))
        self.resizable(False, False)

        container = ctk.CTkFrame(self)
        container.pack(padx=40, pady=20, fill="both", expand=True)

        for frame in (TitleScreen):
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("TitleScreen")

    def show_frame(self, frame):
        frame.tkraise()


if __name__ == "__main__":
    app = MainApplication()
    app.mainloop()