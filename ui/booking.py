import customtkinter as ctk
from tkinter import messagebox
from ui.payment import Payment
from ui.payment import Payment
from ui.payment import Payment

class SeatBooking:

    def __init__(self, movie):

        self.movie = movie
        self.selected_seats = []

        self.window = ctk.CTkToplevel()
        self.window.title("Seat Booking")
        self.window.geometry("1000x720")
        self.window.resizable(False, False)

        title = ctk.CTkLabel(
            self.window,
            text=f"🎬 {movie[1]}",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=10)

        info = ctk.CTkLabel(
            self.window,
            text=f"Price Per Ticket : ₹{movie[5]}",
            font=("Arial", 18)
        )
        info.pack()

        screen = ctk.CTkLabel(
            self.window,
            text="================ SCREEN ================",
            font=("Arial", 20, "bold"),
            text_color="orange"
        )
        screen.pack(pady=20)

        self.seat_frame = ctk.CTkFrame(self.window)
        self.seat_frame.pack()

        self.buttons = {}

        rows = ["A", "B", "C", "D", "E", "F", "G", "H"]

        for r in rows:

            row = ctk.CTkFrame(self.seat_frame)
            row.pack()

            for c in range(1, 11):

                seat = f"{r}{c}"

                btn = ctk.CTkButton(
                    row,
                    text=seat,
                    width=50,
                    height=35,
                    fg_color="green",
                    command=lambda s=seat: self.toggle_seat(s)
                )

                btn.pack(side="left", padx=3, pady=3)

                self.buttons[seat] = btn

        self.summary = ctk.CTkLabel(
            self.window,
            text="Selected Seats : None\nTotal : ₹0",
            font=("Arial", 18, "bold")
        )

        self.summary.pack(pady=20)

        button_frame = ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )

        button_frame.pack()

        ctk.CTkButton(
            button_frame,
            text="Continue To Payment",
            width=220,
            height=45,
            command=self.open_payment
        ).grid(row=0, column=0, padx=10)

        ctk.CTkButton(
            button_frame,
            text="Reset Seats",
            width=150,
            command=self.reset
        ).grid(row=0, column=1, padx=10)

        ctk.CTkButton(
            button_frame,
            text="Close",
            width=120,
            fg_color="red",
            command=self.window.destroy
        ).grid(row=0, column=2, padx=10)

    def toggle_seat(self, seat):

        button = self.buttons[seat]

        if seat in self.selected_seats:

            self.selected_seats.remove(seat)

            button.configure(fg_color="green")

        else:

            self.selected_seats.append(seat)

            button.configure(fg_color="blue")

        total = len(self.selected_seats) * self.movie[5]

        seats = ", ".join(self.selected_seats)

        if seats == "":
            seats = "None"

        self.summary.configure(
            text=f"Selected Seats : {seats}\nTotal : ₹{total}"
        )

    def reset(self):

        for seat in self.selected_seats:

            self.buttons[seat].configure(fg_color="green")

        self.selected_seats.clear()

        self.summary.configure(
            text="Selected Seats : None\nTotal : ₹0"
        )

    def open_payment(self):

        if len(self.selected_seats) == 0:

            messagebox.showerror(
                "Seat Required",
                "Please select at least one seat."
            )

            return

        total = len(self.selected_seats) * self.movie[5]

        self.window.destroy()

        Payment(
            self.movie,
            self.selected_seats,
            total
        )