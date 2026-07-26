import tkinter as tk
from tkinter import messagebox


class Payment:

    def __init__(self, parent, amount=0):

        self.window = tk.Toplevel(parent)
        self.window.title("Payment")
        self.window.geometry("400x300")

        title = tk.Label(
            self.window,
            text="Movie Payment",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=20)


        amount_label = tk.Label(
            self.window,
            text=f"Amount: ₹{amount}",
            font=("Arial", 14)
        )
        amount_label.pack(pady=10)


        pay_btn = tk.Button(
            self.window,
            text="Pay Now",
            bg="green",
            fg="white",
            command=self.payment_success
        )
        pay_btn.pack(pady=20)


    def payment_success(self):

        messagebox.showinfo(
            "Payment",
            "Payment Successful!"
        )

        self.window.destroy()