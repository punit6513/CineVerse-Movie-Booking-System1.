import customtkinter as ctk
from ui.booking import SeatBooking


class MovieDetails:

    def __init__(self, movie):

        self.movie = movie

        self.window = ctk.CTkToplevel()
        self.window.title("Movie Details")
        self.window.geometry("800x650")
        self.window.resizable(False, False)

        # ===========================
        # Title
        # ===========================

        title = ctk.CTkLabel(
            self.window,
            text=movie[1],
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        # ===========================
        # Information Frame
        # ===========================

        info = ctk.CTkFrame(self.window)
        info.pack(padx=20, pady=10, fill="x")

        ctk.CTkLabel(
            info,
            text=f"Genre : {movie[2]}",
            font=("Arial", 18)
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            info,
            text=f"Language : {movie[3]}",
            font=("Arial", 18)
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            info,
            text=f"Duration : {movie[4]}",
            font=("Arial", 18)
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            info,
            text=f"Ticket Price : ₹{movie[5]}",
            font=("Arial", 20, "bold"),
            text_color="green"
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            info,
            text="⭐ Rating : 4.8 / 5",
            font=("Arial", 18)
        ).pack(anchor="w", padx=20, pady=8)

        # ===========================
        # Description
        # ===========================

        description = (
            "Enjoy this movie with Dolby Atmos sound, "
            "4K projection, luxury seats and an unforgettable "
            "cinema experience."
        )

        ctk.CTkLabel(
            self.window,
            text="Description",
            font=("Arial", 22, "bold")
        ).pack(pady=(20, 5))

        desc = ctk.CTkTextbox(
            self.window,
            width=700,
            height=100
        )

        desc.pack()

        desc.insert("1.0", description)

        desc.configure(state="disabled")

        # ===========================
        # Show Time
        # ===========================

        ctk.CTkLabel(
            self.window,
            text="Select Show Time",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        self.show_time = ctk.CTkComboBox(
            self.window,
            width=220,
            values=[
                "10:00 AM",
                "01:30 PM",
                "05:00 PM",
                "09:00 PM"
            ]
        )

        self.show_time.pack()

        self.show_time.set("10:00 AM")

        # ===========================
        # Buttons
        # ===========================

        button_frame = ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )

        button_frame.pack(pady=30)

        ctk.CTkButton(
            button_frame,
            text="🎟 Continue To Seat Booking",
            width=220,
            height=45,
            command=self.book
        ).grid(row=0, column=0, padx=10)

        ctk.CTkButton(
            button_frame,
            text="Close",
            width=120,
            height=45,
            fg_color="red",
            command=self.window.destroy
        ).grid(row=0, column=1, padx=10)

    # ===========================
    # Open Seat Booking
    # ===========================

    def book(self):

        self.window.destroy()

        SeatBooking(self.movie)