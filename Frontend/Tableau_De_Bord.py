# Name : Tableau_De_Bord.py
# Author : Aaron Berclaz
# Date : 26.11.26

import customtkinter as ctk

ctk.set_appearance_mode("light")

# ---------- Couleurs ----------
COL_SIDEBAR = "#1a2035"
COL_SIDEBAR_ACTIVE = "#3a4a7c"
COL_SIDEBAR_HOVER = "#2a3556"
COL_BG = "#f5f7fb"
COL_CARD = "#ffffff"
COL_TITLE = "#1f2937"
COL_SUBTEXT = "#6b7280"
COL_HEADER_BG = "#eef2f6"
COL_LINE = "#e5e7eb"

STATUTS = {
    "En cours": ("#fdecc8", "#b45309"),
    "Ouverte": ("#dde7fb", "#1d4ed8"),
    "Terminée": ("#d9f2e0", "#166534"),
}

STATS = [
    ("Interventions ouvertes", "12"),
    ("En cours", "8"),
    ("Terminées", "34"),
    ("Clients", "128"),
]

INTERVENTIONS = [
    ("INT-041", "MacBook Pro", "Camille Perrin", "Léa Martin", "En cours"),
    ("INT-040", "iPhone 13", "Sarah Rochat", "Non attribué", "Ouverte"),
    ("INT-039", "ThinkPad", "Nicolas Favre", "Alex Dubois", "Terminée"),
]

MENU = ["Vue d'ensemble", "Clients", "Appareils", "Techniciens",
        "Interventions", "Comptes admin"]


class TableauDeBord(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ATELIER+ - Gestion des réparations")
        self.geometry("1100x720")
        self.minsize(900, 600)
        self.configure(fg_color=COL_BG)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.menu_buttons = {}
        self.creer_sidebar()
        self.creer_contenu()

    # ---------- Barre latérale ----------
    def creer_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COL_SIDEBAR)
        sidebar.grid(row=0, column=0, sticky="nsw")
        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar, text="ATELIER+", text_color="white",
            font=ctk.CTkFont(size=22, weight="bold"),
        ).pack(anchor="w", padx=16, pady=(18, 0))

        ctk.CTkLabel(
            sidebar, text="GESTION DES RÉPARATIONS", text_color="#c7cde0",
            font=ctk.CTkFont(size=9),
        ).pack(anchor="w", padx=16, pady=(2, 14))

        ctk.CTkLabel(
            sidebar, text="MENU", text_color="#c7cde0",
            font=ctk.CTkFont(size=9),
        ).pack(anchor="w", padx=16, pady=(0, 6))

        for nom in MENU:
            btn = ctk.CTkButton(
                sidebar, text=nom, anchor="w", height=36, corner_radius=4,
                fg_color="transparent", hover_color=COL_SIDEBAR_HOVER,
                text_color="white", font=ctk.CTkFont(size=12),
                command=lambda n=nom: self.selectionner(n),
            )
            btn.pack(fill="x", padx=12, pady=3)
            self.menu_buttons[nom] = btn

        self.selectionner("Vue d'ensemble")

    def selectionner(self, nom):
        for n, btn in self.menu_buttons.items():
            btn.configure(fg_color=COL_SIDEBAR_ACTIVE if n == nom else "transparent")

    # ---------- Contenu principal ----------
    def creer_contenu(self):
        main = ctk.CTkFrame(self, fg_color=COL_BG, corner_radius=0)
        main.grid(row=0, column=1, sticky="nsew", padx=24, pady=20)
        main.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            main, text="Vue d'ensemble", text_color=COL_TITLE,
            font=ctk.CTkFont(size=26, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            main, text="Résumé de l'activité de l'atelier", text_color=COL_SUBTEXT,
            font=ctk.CTkFont(size=12),
        ).grid(row=1, column=0, sticky="w", pady=(6, 14))

        self.creer_cartes(main).grid(row=2, column=0, sticky="ew", padx=(8, 0))

        ctk.CTkLabel(
            main, text="Dernières interventions", text_color=COL_TITLE,
            font=ctk.CTkFont(size=16, weight="bold"),
        ).grid(row=3, column=0, sticky="w", pady=(22, 10))

        self.creer_tableau(main).grid(row=4, column=0, sticky="ew")

    def creer_cartes(self, parent):
        conteneur = ctk.CTkFrame(parent, fg_color=COL_BG)
        for i, (titre, valeur) in enumerate(STATS):
            conteneur.grid_columnconfigure(i, weight=1, uniform="stat")
            carte = ctk.CTkFrame(conteneur, fg_color=COL_CARD, corner_radius=8, height=80)
            carte.grid(row=0, column=i, sticky="ew", padx=(0, 2))
            carte.grid_propagate(False)
            ctk.CTkLabel(
                carte, text=titre, text_color=COL_SUBTEXT, font=ctk.CTkFont(size=11),
            ).pack(anchor="w", padx=14, pady=(12, 0))
            ctk.CTkLabel(
                carte, text=valeur, text_color=COL_TITLE,
                font=ctk.CTkFont(size=24, weight="bold"),
            ).pack(anchor="w", padx=14)
        return conteneur

    def creer_tableau(self, parent):
        tableau = ctk.CTkFrame(parent, fg_color=COL_BG, corner_radius=0)
        for c in range(5):
            tableau.grid_columnconfigure(c, weight=1, uniform="col")

        # En-tête
        entete = ctk.CTkFrame(tableau, fg_color=COL_HEADER_BG, corner_radius=0, height=42)
        entete.grid(row=0, column=0, columnspan=5, sticky="ew")
        for c in range(5):
            entete.grid_columnconfigure(c, weight=1, uniform="col")
        for c, nom in enumerate(["RÉFÉRENCE", "APPAREIL", "CLIENT", "TECHNICIEN", "STATUT"]):
            ctk.CTkLabel(
                entete, text=nom, text_color=COL_SUBTEXT,
                font=ctk.CTkFont(size=9, weight="bold"),
            ).grid(row=0, column=c, sticky="w", padx=(8, 0), pady=14)

        # Lignes
        for r, (ref, appareil, client, tech, statut) in enumerate(INTERVENTIONS, start=1):
            ligne = ctk.CTkFrame(tableau, fg_color=COL_CARD, corner_radius=0, height=44)
            ligne.grid(row=r * 2 - 1 + 1, column=0, columnspan=5, sticky="ew", pady=(14 if r == 1 else 0, 0))
            for c in range(5):
                ligne.grid_columnconfigure(c, weight=1, uniform="col")

            ctk.CTkLabel(ligne, text=ref, text_color=COL_TITLE,
                         font=ctk.CTkFont(size=10, weight="bold")
                         ).grid(row=0, column=0, sticky="w", padx=(8, 0), pady=14)
            for c, texte in enumerate([appareil, client, tech], start=1):
                ctk.CTkLabel(ligne, text=texte, text_color=COL_SUBTEXT,
                             font=ctk.CTkFont(size=10)
                             ).grid(row=0, column=c, sticky="w", padx=(8, 0))

            bg, fg = STATUTS[statut]
            ctk.CTkLabel(
                ligne, text=statut, fg_color=bg, text_color=fg, corner_radius=4,
                width=70, height=22, font=ctk.CTkFont(size=9, weight="bold"),
            ).grid(row=0, column=4, sticky="w", padx=(8, 0))

            ctk.CTkFrame(tableau, height=1, fg_color=COL_LINE, corner_radius=0
                         ).grid(row=r * 2 + 1, column=0, columnspan=5, sticky="ew")
        return tableau


if __name__ == "__main__":
    app = TableauDeBord()
    app.mainloop()
