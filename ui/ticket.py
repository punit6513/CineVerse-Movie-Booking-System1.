import customtkinter as ctk
from tkinter import messagebox
import qrcode
import os
from reportlab.pdfgen import canvas

class Ticket:

    def __init__(self, movie, seats, total, payment):

        self.movie = movie
        self.seats = seats
        self.total = total
        self.payment = payment

        self.window = ctk.CTkToplevel()
        self.window.title("Movie Ticket")
        self.window.geometry("700x750")

        ctk.CTkLabel(
            self.window,
            text="🎟 CineVerse Ticket",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        ticket = ctk.CTkFrame(self.window)
        ticket.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            ticket,
            text=f"Movie : {movie[1]}",
            font=("Arial",18)
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            ticket,
            text=f"Seats : {', '.join(seats)}",
            font=("Arial",18)
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            ticket,
            text=f"Tickets : {len(seats)}",
            font=("Arial",18)
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            ticket,
            text=f"Payment : {payment}",
            font=("Arial",18)
        ).pack(anchor="w", padx=20, pady=8)

        ctk.CTkLabel(
            ticket,
            text=f"Amount : ₹{total}",
            font=("Arial",22,"bold"),
            text_color="green"
        ).pack(anchor="w", padx=20, pady=10)

        ctk.CTkButton(
            self.window,
            text="Generate QR Code",
            command=self.generate_qr
        ).pack(pady=15)

        ctk.CTkButton(
            self.window,
            text="Generate PDF Ticket",
            command=self.generate_pdf
        ).pack(pady=15)

        ctk.CTkButton(
            self.window,
            text="Close",
            fg_color="red",
            command=self.window.destroy
        ).pack(pady=20)

    def generate_qr(self):

        data = f"""
Movie : {self.movie[1]}
Seats : {', '.join(self.seats)}
Amount : ₹{self.total}
Payment : {self.payment}
"""

        img = qrcode.make(data)

        if not os.path.exists("tickets"):
            os.mkdir("tickets")

        img.save("tickets/ticket_qr.png")

        messagebox.showinfo(
            "Success",
            "QR Code saved in tickets folder."
        )

    def generate_pdf(self):

        if not os.path.exists("tickets"):
            os.mkdir("tickets")

        pdf = canvas.Canvas("tickets/movie_ticket.pdf")

        pdf.setFont("Helvetica-Bold",20)
        pdf.drawString(180,800,"CineVerse Ticket")

        pdf.setFont("Helvetica",14)

        pdf.drawString(80,750,f"Movie : {self.movie[1]}")
        pdf.drawString(80,720,f"Seats : {', '.join(self.seats)}")
        pdf.drawString(80,690,f"Tickets : {len(self.seats)}")
        pdf.drawString(80,660,f"Payment : {self.payment}")
        pdf.drawString(80,630,f"Amount : ₹{self.total}")

        pdf.save()

        messagebox.showinfo(
            "Success",
            "PDF Ticket saved in tickets folder."
        )