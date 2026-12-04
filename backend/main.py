# Name: main.py
# Author: Thomas Mendes
# Date: 04.12.26

import customtkinter as ctk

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
    "Comptes admin"
]


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("ATELIER+ - Gestion des réparations")
        self.geometry("1100x720")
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

        # Change la couleur du bouton sélectionné
        for n, btn in self.menu_buttons.items():

            if n == nom:
                btn.configure(
                    fg_color=COL_SIDEBAR_ACTIVE
                )

            else:
                btn.configure(
                    fg_color="transparent"
                )


        # Supprime l'ancienne page
        for widget in self.zone.winfo_children():
            widget.destroy()


        # Affiche le nom de la nouvelle page
        ctk.CTkLabel(
            self.zone,
            text=nom,
            text_color=COL_TITLE,
            font=ctk.CTkFont(size=30, weight="bold")
        ).pack(
            anchor="nw",
            padx=30,
            pady=30
        )

app = App()
app.mainloop()