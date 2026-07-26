import customtkinter as ctk
from tkinter import messagebox


class Payment:

    def __init__(self, movie, seats, total):

        self.window = ctk.CTkToplevel()
        self.window.title("Payment")
        self.window.geometry("500x400")

        ctk.CTkLabel(
            self.window,
            text="Payment Screen",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(
            self.window,
            text=f"Movie: {movie[1]}",
            font=("Arial", 18)
        ).pack(pady=10)

        ctk.CTkLabel(
            self.window,
            text=f"Seats: {', '.join(seats)}",
            font=("Arial", 18)
        ).pack(pady=10)

        ctk.CTkLabel(
            self.window,
            text=f"Total: ₹{total}",
            font=("Arial", 20, "bold"),
            text_color="green"
        ).pack(pady=10)

        ctk.CTkButton(
            self.window,
            text="Pay Now",
            command=self.pay
        ).pack(pady=20)

    def pay(self):
        messagebox.showinfo(
            "Success",
            "Payment Successful!"
        )
        self.window.destroy()