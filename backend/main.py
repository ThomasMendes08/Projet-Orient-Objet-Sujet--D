# Name: main.py
# Author: Thomas Mendes
# Date: 04.12.26

import customtkinter as ctk
from Frontend.Clients import Clients
from Frontend.customer_appareils import AppareilsApp
from Frontend.Techniciens import Techniciens
from Frontend.customer_Interventions import InterventionsApp
from Frontend.Comptes_admin import ComptesAdmins
from Frontend.customer_intervention_detail import  DetailInterventionApp
from Frontend.Vue_Ensemble import VueEnsemble
ctk.set_appearance_mode("light")

#Couleurs
COL_SIDEBAR = "#1a2035"
COL_SIDEBAR_ACTIVE = "#3a4a7c"
COL_SIDEBAR_HOVER = "#2a3556"
COL_BG = "#f5f7fb"
COL_TITLE = "#1f2937"


MENU = [
    "Vue d'ensemble",
    "Clients",
    "Appareils",
    "Techniciens",
    "Interventions",
    "Comptes admin",
    "Détails des interventions"
]


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("ATELIER+ - Gestion des réparations")
        self.geometry("1250x870")
        self.minsize(900, 600)
        self.configure(fg_color=COL_BG)

        # Colonnes
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Pour enregistrer les boutons
        self.menu_buttons = {}

        # Création de la barre latérale
        self.creer_sidebar()

        # Création de la zone centrale
        self.zone = ctk.CTkFrame(
            self,
            fg_color=COL_BG,
            corner_radius=0
        )

        self.zone.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        # Page affichée au démarrage
        self.selectionner("Vue d'ensemble")


    #Barre latérale
    def creer_sidebar(self):

        sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
            fg_color=COL_SIDEBAR
        )

        sidebar.grid(
            row=0,
            column=0,
            sticky="nsw"
        )

        sidebar.grid_propagate(False)


        # ATELIER+
        ctk.CTkLabel(
            sidebar,
            text="ATELIER+",
            text_color="white",
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(
            anchor="w",
            padx=16,
            pady=(18, 0)
        )


        # Sous-titre
        ctk.CTkLabel(
            sidebar,
            text="GESTION DES RÉPARATIONS",
            text_color="#c7cde0",
            font=ctk.CTkFont(size=9)
        ).pack(
            anchor="w",
            padx=16,
            pady=(2, 14)
        )


        # MENU
        ctk.CTkLabel(
            sidebar,
            text="MENU",
            text_color="#c7cde0",
            font=ctk.CTkFont(size=9)
        ).pack(
            anchor="w",
            padx=16,
            pady=(0, 6)
        )

        # Création des boutons
        for nom in MENU:

            btn = ctk.CTkButton(
                sidebar,
                text=nom,
                anchor="w",
                height=36,
                corner_radius=4,
                fg_color="transparent",
                hover_color=COL_SIDEBAR_HOVER,
                text_color="white",
                font=ctk.CTkFont(size=12),

                # Quand on clique sur le bouton
                command=lambda n=nom: self.selectionner(n)
            )

            btn.pack(
                fill="x",
                padx=12,
                pady=3
            )

            self.menu_buttons[nom] = btn

    #Changement de page
    def selectionner(self, nom):

        # Change la couleur du bouton
        for n, btn in self.menu_buttons.items():
            if n == nom:
                btn.configure(fg_color=COL_SIDEBAR_ACTIVE)
            else:
                btn.configure(fg_color="transparent")

        # Efface l'ancienne page
        for widget in self.zone.winfo_children():
            widget.destroy()

        # Affiche la bonne page
        if nom == "Vue d'ensemble":
            page = VueEnsemble(self.zone)
            page.creer_contenu()

        elif nom == "Clients":
            page = Clients(self.zone)

        elif nom == "Appareils":
            page = AppareilsApp(self.zone)
            page.pack(fill="both", expand=True)

        elif nom == "Techniciens":
            page = Techniciens(self.zone)

        elif nom == "Interventions":
            page = InterventionsApp(self.zone)
            page.pack(fill="both", expand=True)

        elif nom == "Comptes admin":
            page = ComptesAdmins(self.zone)

        elif nom == "Détails des interventions":
            page = DetailInterventionApp(self.zone)
            page.pack(fill="both", expand=True)


        else:
            return

        # Affiche la page
        page.pack(fill="both", expand=True)

app = App()
app.mainloop()