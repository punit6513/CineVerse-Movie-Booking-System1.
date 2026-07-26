import customtkinter as ctk
import sqlite3
from tkinter import messagebox


class BookingHistory:

    def __init__(self):

        self.window = ctk.CTkToplevel()
        self.window.title("Booking History")
        self.window.geometry("900x600")

        ctk.CTkLabel(
            self.window,
            text="🎟 Booking History",
            font=("Arial", 28, "bold")
        ).pack(pady=20)

        # Search Box
        top = ctk.CTkFrame(self.window)
        top.pack(fill="x", padx=20)

        self.search = ctk.CTkEntry(
            top,
            width=300,
            placeholder_text="Search Movie..."
        )

        self.search.pack(side="left", padx=10)

        ctk.CTkButton(
            top,
            text="Search",
            command=self.search_booking
        ).pack(side="left")

        self.table = ctk.CTkScrollableFrame(
            self.window,
            width=850,
            height=420
        )

        self.table.pack(pady=20)

        self.load_bookings()

    def load_bookings(self):

        for widget in self.table.winfo_children():
            widget.destroy()

        conn = sqlite3.connect("movies.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT id, movie, seat, amount, booking_date
        FROM bookings
        ORDER BY id DESC
        """)

        bookings = cursor.fetchall()

        conn.close()

        if len(bookings) == 0:

            ctk.CTkLabel(
                self.table,
                text="No Booking Found",
                font=("Arial",20)
            ).pack(pady=30)

            return

        for booking in bookings:

            card = ctk.CTkFrame(self.table)

            card.pack(fill="x", padx=10, pady=10)

            ctk.CTkLabel(
                card,
                text=f"Movie : {booking[1]}",
                font=("Arial",18,"bold")
            ).pack(anchor="w", padx=20, pady=5)

            ctk.CTkLabel(
                card,
                text=f"Seats : {booking[2]}"
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=f"Amount : ₹{booking[3]}"
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=f"Date : {booking[4]}"
            ).pack(anchor="w", padx=20)

            ctk.CTkButton(
                card,
                text="Cancel Booking",
                fg_color="red",
                command=lambda i=booking[0]: self.cancel_booking(i)
            ).pack(anchor="e", padx=20, pady=10)

    def search_booking(self):

        keyword = self.search.get()

        for widget in self.table.winfo_children():
            widget.destroy()

        conn = sqlite3.connect("movies.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT id,movie,seat,amount,booking_date
        FROM bookings
        WHERE movie LIKE ?
        """, ('%'+keyword+'%',))

        bookings = cursor.fetchall()

        conn.close()

        if len(bookings)==0:

            ctk.CTkLabel(
                self.table,
                text="No Result Found"
            ).pack(pady=20)

            return

        for booking in bookings:

            card = ctk.CTkFrame(self.table)

            card.pack(fill="x", padx=10, pady=10)

            ctk.CTkLabel(
                card,
                text=booking[1],
                font=("Arial",18,"bold")
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text="Seats : "+booking[2]
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=f"Amount : ₹{booking[3]}"
            ).pack(anchor="w", padx=20)

            ctk.CTkButton(
                card,
                text="Cancel",
                fg_color="red",
                command=lambda i=booking[0]: self.cancel_booking(i)
            ).pack(anchor="e", padx=20, pady=10)

    def cancel_booking(self, booking_id):

        answer = messagebox.askyesno(
            "Confirm",
            "Cancel this booking?"
        )

        if not answer:
            return

        conn = sqlite3.connect("movies.db")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM bookings WHERE id=?",
            (booking_id,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Booking Cancelled Successfully."
        )

        self.load_bookings()