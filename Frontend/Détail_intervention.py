# Name: Détail_intervention.py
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


class DetailInterventions(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color="#f5f7fb"
        )
        # Titre de la page
        titre = ctk.CTkLabel(
            self,
            text="Détail des interventions",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color="#1f2937"
        )
        titre.pack(
            anchor="nw",
            padx=30,
            pady=30
        )