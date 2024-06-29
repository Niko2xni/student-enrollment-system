import customtkinter as ctk
from title import TitleScreen
from admission import AdmissionScreen
from about import AboutUs
from record import ViewRecord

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

        #Container frame to hold all other frames
        container = ctk.CTkFrame(self)
        container.pack(padx=40, pady=20, fill="both", expand=True)
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

        #Dictionary to hold the frames
        self.frames = {}

        #Create instances of TitleScreen and ViewRecord and store them in the dictionary
        for F in (TitleScreen, AdmissionScreen, AboutUs, ViewRecord):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame

            #Place all frames in the same location; the one on top will be visible
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("TitleScreen")

    def show_frame(self, page_name):
        #Bring the frame with the given page name to the front
        frame = self.frames[page_name]
        frame.tkraise()


if __name__ == "__main__":
    app = MainApplication()
    app.mainloop()