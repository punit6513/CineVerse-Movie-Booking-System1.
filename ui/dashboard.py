import customtkinter as ctk
import sqlite3
from tkinter import messagebox

from ui.movie_details import MovieDetails
from ui.history import BookingHistory
from ui.admin import AdminPanel
from PIL import Image


class Dashboard:


    def __init__(self, root):

        self.root = root

        self.root.title("🎬 CineVerse Dashboard")
        self.root.geometry("1200x700")


        # ================= SIDEBAR =================

        self.sidebar = ctk.CTkFrame(
            self.root,
            width=220
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )


        ctk.CTkLabel(
            self.sidebar,
            text="🎬 CineVerse",
            font=("Arial",26,"bold")
        ).pack(
            pady=30
        )


        ctk.CTkButton(
            self.sidebar,
            text="🏠 Dashboard",
            command=self.load_movies
        ).pack(
            fill="x",
            padx=20,
            pady=10
        )


        ctk.CTkButton(
            self.sidebar,
            text="🎟 My Booking",
            command=self.open_history
        ).pack(
            fill="x",
            padx=20,
            pady=10
        )


        ctk.CTkButton(
            self.sidebar,
            text="👨‍💼 Admin Panel",
            command=self.open_admin
        ).pack(
            fill="x",
            padx=20,
            pady=10
        )


        ctk.CTkButton(
            self.sidebar,
            text="🌙 Dark Mode",
            command=self.dark_mode
        ).pack(
            fill="x",
            padx=20,
            pady=10
        )


        ctk.CTkButton(
            self.sidebar,
            text="Exit",
            fg_color="red",
            command=self.root.destroy
        ).pack(
            fill="x",
            padx=20,
            pady=10
        )


        # ================= MAIN AREA =================


        self.main = ctk.CTkFrame(
            self.root
        )

        self.main.pack(
            side="left",
            fill="both",
            expand=True
        )


        ctk.CTkLabel(
            self.main,
            text="🎬 Available Movies",
            font=("Arial",30,"bold")
        ).pack(
            pady=20
        )


        # Search

        search_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        search_frame.pack()


        self.search_box = ctk.CTkEntry(
            search_frame,
            width=350,
            placeholder_text="Search Movie..."
        )

        self.search_box.grid(
            row=0,
            column=0,
            padx=10
        )


        ctk.CTkButton(
            search_frame,
            text="Search",
            command=self.search_movie
        ).grid(
            row=0,
            column=1
        )


        # Movie Area

        self.movie_frame = ctk.CTkScrollableFrame(
            self.main,
            width=850,
            height=450
        )

        self.movie_frame.pack(
            pady=20
        )


        self.load_movies()



    # ================= LOAD MOVIES =================


    def load_movies(self):


        for widget in self.movie_frame.winfo_children():

            widget.destroy()



        try:

            conn = sqlite3.connect(
                "movies.db"
            )

            cursor = conn.cursor()


            cursor.execute(
                "SELECT * FROM movies"
            )


            movies = cursor.fetchall()


            conn.close()



            for movie in movies:

                self.movie_card(movie)



        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )



    # ================= MOVIE CARD =================


    def movie_card(self,movie):


        card = ctk.CTkFrame(
            self.movie_frame
        )


        card.pack(
            fill="x",
            padx=10,
            pady=10
        )


        ctk.CTkLabel(
            card,
            text=movie[1],
            font=("Arial",22,"bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=5
        )


        ctk.CTkLabel(
            card,
            text=f"Genre : {movie[2]}"
        ).pack(
            anchor="w",
            padx=20
        )


        ctk.CTkLabel(
            card,
            text=f"Language : {movie[3]}"
        ).pack(
            anchor="w",
            padx=20
        )


        ctk.CTkLabel(
            card,
            text=f"Duration : {movie[4]}"
        ).pack(
            anchor="w",
            padx=20
        )


        ctk.CTkLabel(
            card,
            text=f"Price : ₹{movie[5]}",
            text_color="green",
            font=("Arial",16,"bold")
        ).pack(
            anchor="w",
            padx=20
        )


        ctk.CTkButton(
            card,
            text="🎟 Book Now",
            command=lambda m=movie:self.open_movie(m)
        ).pack(
            anchor="e",
            padx=20,
            pady=10
        )



    # ================= SEARCH =================


    def search_movie(self):


        keyword = self.search_box.get()


        for widget in self.movie_frame.winfo_children():

            widget.destroy()



        conn = sqlite3.connect(
            "movies.db"
        )

        cursor = conn.cursor()


        cursor.execute(
            """
            SELECT *
            FROM movies
            WHERE name LIKE ?
            """,
            ('%'+keyword+'%',)
        )


        movies = cursor.fetchall()


        conn.close()



        for movie in movies:

            self.movie_card(movie)



    # ================= OPEN MOVIE =================


    def open_movie(self,movie):

        MovieDetails(movie)



    # ================= HISTORY =================


    def open_history(self):

        BookingHistory()



    # ================= ADMIN =================


    def open_admin(self):

        AdminPanel()



    # ================= DARK MODE =================


    def dark_mode(self):

        ctk.set_appearance_mode("dark")

        