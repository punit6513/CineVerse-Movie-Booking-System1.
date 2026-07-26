import customtkinter as ctk
import time
import threading


class Splash:


    def __init__(self):

        self.root = ctk.CTk()

        self.root.geometry("600x400")

        self.root.title("CineVerse")


        ctk.CTkLabel(
            self.root,
            text="🎬",
            font=("Arial",70)
        ).pack(pady=30)


        ctk.CTkLabel(
            self.root,
            text="CineVerse",
            font=("Arial",40,"bold")
        ).pack()


        ctk.CTkLabel(
            self.root,
            text="Movie Booking System",
            font=("Arial",18)
        ).pack(pady=10)



        self.progress = ctk.CTkProgressBar(
            self.root,
            width=400
        )

        self.progress.pack(
            pady=30
        )

        self.progress.set(0)


        threading.Thread(
            target=self.loading
        ).start()


        self.root.mainloop()



    def loading(self):

        for i in range(101):

            self.progress.set(
                i/100
            )

            time.sleep(0.03)


        self.root.destroy()


        import main
