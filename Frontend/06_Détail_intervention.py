# Name: 06_Détail_intervention.py
# Author: Thomas Mendes
# Date: 04.12.26



import customtkinter as ctk

ctk.set_appearance_mode("light")

# ---------- Couleurs ----------
COL_BG = "#f5f7fb"
COL_CARD = "#ffffff"
COL_TITLE = "#1f2937"
COL_SUBTEXT = "#6b7280"
COL_HEADER_BG = "#eef2f6"
COL_LINE = "#e5e7eb"  


MENU = ["Vue d'ensemble", "Clients", "Appareils", "Techniciens",
        "Interventions", "Comptes admin"]


class DetailIntervention(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ATELIER+ - Gestion des réparations")
        self.geometry("1100x720")
        self.minsize(900, 600)
        self.configure(fg_color=COL_BG)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.menu_buttons = {}

app = DetailIntervention()
app.mainloop()
