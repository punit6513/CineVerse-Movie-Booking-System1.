import customtkinter as ctk
import sqlite3
from tkinter import messagebox


class AdminPanel:


    def __init__(self):

        self.window = ctk.CTkToplevel()

        self.window.title(
            "🎬 CineVerse Admin Panel"
        )

        self.window.geometry(
            "1000x700"
        )


        # Title

        ctk.CTkLabel(
            self.window,
            text="🎬 Admin Dashboard",
            font=("Arial",30,"bold")
        ).pack(pady=20)



        # Statistics Frame

        self.stats_frame = ctk.CTkFrame(
            self.window
        )

        self.stats_frame.pack(
            fill="x",
            padx=20
        )


        self.movie_label = ctk.CTkLabel(
            self.stats_frame,
            text="Movies : 0",
            font=("Arial",18)
        )

        self.movie_label.grid(
            row=0,
            column=0,
            padx=30,
            pady=20
        )


        self.booking_label = ctk.CTkLabel(
            self.stats_frame,
            text="Bookings : 0",
            font=("Arial",18)
        )

        self.booking_label.grid(
            row=0,
            column=1,
            padx=30
        )


        self.revenue_label = ctk.CTkLabel(
            self.stats_frame,
            text="Revenue : ₹0",
            font=("Arial",18)
        )

        self.revenue_label.grid(
            row=0,
            column=2,
            padx=30
        )



        # Booking List


        ctk.CTkLabel(
            self.window,
            text="All Bookings",
            font=("Arial",22,"bold")
        ).pack(
            pady=20
        )


        self.booking_frame = ctk.CTkScrollableFrame(
            self.window,
            width=900,
            height=350
        )

        self.booking_frame.pack()


        self.load_data()



    # =========================
    # Load Data
    # =========================


    def load_data(self):


        for widget in self.booking_frame.winfo_children():

            widget.destroy()



        conn = sqlite3.connect(
            "movies.db"
        )

        cursor = conn.cursor()



        # Movies Count

        cursor.execute(
            "SELECT COUNT(*) FROM movies"
        )

        movies = cursor.fetchone()[0]



        # Booking Data

        cursor.execute(
            """
            SELECT id,movie,seat,amount,booking_date
            FROM bookings
            """
        )


        bookings = cursor.fetchall()



        conn.close()



        total = 0

        for b in bookings:

            total += b[3]



        self.movie_label.configure(
            text=f"Movies : {movies}"
        )


        self.booking_label.configure(
            text=f"Bookings : {len(bookings)}"
        )


        self.revenue_label.configure(
            text=f"Revenue : ₹{total}"
        )



        # Display Booking


        for booking in bookings:


            card = ctk.CTkFrame(
                self.booking_frame
            )


            card.pack(
                fill="x",
                pady=8,
                padx=10
            )



            ctk.CTkLabel(
                card,
                text=f"Movie : {booking[1]}",
                font=("Arial",16,"bold")
            ).pack(
                anchor="w",
                padx=15
            )


            ctk.CTkLabel(
                card,
                text=f"Seat : {booking[2]}"
            ).pack(
                anchor="w",
                padx=15
            )


            ctk.CTkLabel(
                card,
                text=f"Amount : ₹{booking[3]}"
            ).pack(
                anchor="w",
                padx=15
            )


            ctk.CTkButton(
                card,
                text="Delete Booking",
                fg_color="red",
                command=lambda i=booking[0]:
                self.delete_booking(i)
            ).pack(
                anchor="e",
                padx=15,
                pady=5
            )



    # =========================
    # Delete Booking
    # =========================


    def delete_booking(self,id):


        result = messagebox.askyesno(
            "Confirm",
            "Delete this booking?"
        )


        if result:


            conn = sqlite3.connect(
                "movies.db"
            )

            cursor = conn.cursor()


            cursor.execute(
                "DELETE FROM bookings WHERE id=?",
                (id,)
            )


            conn.commit()

            conn.close()



            messagebox.showinfo(
                "Success",
                "Booking Deleted"
            )


            self.load_data()