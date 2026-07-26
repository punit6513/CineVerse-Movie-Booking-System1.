import customtkinter as ctk
import sqlite3
from tkinter import messagebox


class LoginPage:

    def __init__(self, root):

        self.root = root

        frame = ctk.CTkFrame(root)

        frame.pack(expand=True)

        title = ctk.CTkLabel(
            frame,
            text="🎬 CineVerse",
            font=("Arial",32,"bold")
        )

        title.pack(pady=20)

        self.email = ctk.CTkEntry(
            frame,
            width=300,
            placeholder_text="Email"
        )

        self.email.pack(pady=10)

        self.password = ctk.CTkEntry(
            frame,
            width=300,
            show="*",
            placeholder_text="Password"
        )

        self.password.pack(pady=10)

        login = ctk.CTkButton(
            frame,
            width=300,
            text="Login",
            command=self.login
        )

        login.pack(pady=15)

        register = ctk.CTkButton(
            frame,
            width=300,
            text="Register",
            command=self.register
        )

        register.pack()

    def login(self):

        email = self.email.get()

        password = self.password.get()

        conn = sqlite3.connect("movies.db")

        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email,password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )

        else:

            messagebox.showerror(
                "Error",
                "Invalid Email or Password"
            )

    def register(self):

        win = ctk.CTkToplevel()

        win.title("Register")

        win.geometry("450x500")

        name = ctk.CTkEntry(
            win,
            width=300,
            placeholder_text="Full Name"
        )

        name.pack(pady=15)

        email = ctk.CTkEntry(
            win,
            width=300,
            placeholder_text="Email"
        )

        email.pack(pady=15)

        password = ctk.CTkEntry(
            win,
            width=300,
            show="*",
            placeholder_text="Password"
        )

        password.pack(pady=15)

        def save():

            conn = sqlite3.connect("movies.db")

            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO users(fullname,email,password) VALUES(?,?,?)",
                (
                    name.get(),
                    email.get(),
                    password.get()
                )
            )

            conn.commit()

            conn.close()

            messagebox.showinfo(
                "Success",
                "Registration Successful"
            )

            win.destroy()

        ctk.CTkButton(
            win,
            text="Create Account",
            command=save
        ).pack(pady=20)