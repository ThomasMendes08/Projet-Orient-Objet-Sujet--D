"""
Nom du fichier       : customer_Detail_Intervention.py
Auteur               : Even
Date de création     : 07.12.2026
Date de modification : 07.12.2026
"""

import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class DetailInterventionApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ==================================================
        # FENÊTRE PRINCIPALE
        # ==================================================
        self.title("ATELIER+ - Détail de l'intervention")

        largeur = 1251
        hauteur = 855
        x = (self.winfo_screenwidth() - largeur) // 2
        y = (self.winfo_screenheight() - hauteur) // 2

        self.geometry(f"{largeur}x{hauteur}+{x}+{y}")
        self.minsize(1251, 855)
        self.configure(fg_color="#F2F5FA")

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ==================================================
        # BARRE LATÉRALE
        # ==================================================
        self.left = ctk.CTkFrame(
            self,
            width=205,
            corner_radius=0,
            fg_color="#192235"
        )
        self.left.grid(row=0, column=0, sticky="nsew")
        self.left.grid_propagate(False)

        ctk.CTkLabel(
            self.left,
            text="ATELIER+",
            font=("Arial", 20, "bold"),
            text_color="white"
        ).place(x=25, y=25)

        ctk.CTkLabel(
            self.left,
            text="GESTION DES RÉPARATIONS",
            font=("Arial", 8),
            text_color="#AAB4C5"
        ).place(x=25, y=53)

        ctk.CTkLabel(
            self.left,
            text="MENU",
            font=("Arial", 9),
            text_color="#AAB4C5"
        ).place(x=25, y=90)

        self.devices_button = ctk.CTkButton(
            self.left,
            text="Appareils",
            width=155,
            height=38,
            corner_radius=5,
            fg_color="transparent",
            hover_color="#263650",
            text_color="white",
            font=("Arial", 12),
            anchor="w"
        )
        self.devices_button.place(x=25, y=115)

        self.interventions_button = ctk.CTkButton(
            self.left,
            text="Interventions",
            width=155,
            height=38,
            corner_radius=5,
            fg_color="#344B78",
            hover_color="#405B8F",
            text_color="white",
            font=("Arial", 12),
            anchor="w"
        )
        self.interventions_button.place(x=25, y=160)

        self.profile_button = ctk.CTkButton(
            self.left,
            text="Profil",
            width=155,
            height=38,
            corner_radius=5,
            fg_color="transparent",
            hover_color="#263650",
            text_color="white",
            font=("Arial", 12),
            anchor="w"
        )
        self.profile_button.place(x=25, y=205)

        # ==================================================
        # ZONE PRINCIPALE
        # ==================================================
        self.right = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#F2F5FA"
        )
        self.right.grid(row=0, column=1, sticky="nsew")
        self.right.grid_columnconfigure(0, weight=1)

        # Titre et sous-titre
        ctk.CTkLabel(
            self.right,
            text="Détails de l’intervention INT-041",
            font=("Arial", 25, "bold"),
            text_color="#202939"
        ).place(x=25, y=24)

        ctk.CTkLabel(
            self.right,
            text="Ouverte le 06.11.2026 · Client : Camille Perrin",
            font=("Arial", 11),
            text_color="#8792A5"
        ).place(x=27, y=67)

        # Bouton retour
        self.back_button = ctk.CTkButton(
            self.right,
            text="Retour",
            width=175,
            height=34,
            corner_radius=5,
            fg_color="#3155B7",
            hover_color="#26479F",
            text_color="white",
            font=("Arial", 11),
            anchor="w"
        )
        self.back_button.place(x=25, y=100)

        # ==================================================
        # CARTE : INFORMATIONS
        # ==================================================
        self.info_card = ctk.CTkFrame(
            self.right,
            height=205,
            corner_radius=10,
            fg_color="white"
        )
        self.info_card.place(x=25, y=155, relwidth=0.94)
        self.info_card.pack_propagate(False)

        ctk.CTkLabel(
            self.info_card,
            text="Informations",
            font=("Arial", 14, "bold"),
            text_color="#202939"
        ).place(x=15, y=13)

        informations = [
            ("Appareil :", "MacBook Pro 14 pouces"),
            ("Panne signalée :", "L’ordinateur ne démarre plus."),
            ("Technicien :", "Léa Martin"),
            ("Date d’ouverture :", "06.11.2026"),
        ]

        y_ligne = 48
        for libelle, valeur in informations:
            ctk.CTkLabel(
                self.info_card,
                text=libelle,
                font=("Arial", 10),
                text_color="#8792A5",
                anchor="w"
            ).place(x=15, y=y_ligne)

            ctk.CTkLabel(
                self.info_card,
                text=valeur,
                font=("Arial", 10),
                text_color="#202939",
                anchor="w"
            ).place(x=170, y=y_ligne)

            y_ligne += 37

        # ==================================================
        # TABLEAU : STATUT ACTUEL
        # ==================================================
        self.status_card = ctk.CTkFrame(
            self.right,
            height=95,
            corner_radius=10,
            fg_color="white"
        )
        self.status_card.place(x=25, y=375, relwidth=0.94)
        self.status_card.pack_propagate(False)

        ctk.CTkLabel(
            self.status_card,
            text="Statut actuel :",
            font=("Arial", 14, "bold"),
            text_color="#202939"
        ).place(x=15, y=10)

        # Badge indiquant clairement le statut actuel de l'intervention
        statut_actuel = ctk.CTkFrame(
            self.status_card,
            width=105,
            height=24,
            corner_radius=5,
            fg_color="#FFF0D6"
        )
        statut_actuel.place(x=130, y=8)
        statut_actuel.pack_propagate(False)

        ctk.CTkLabel(
            statut_actuel,
            text="EN COURS",
            font=("Arial", 10, "bold"),
            text_color="#A66A16"
        ).place(relx=0.5, rely=0.5, anchor="center")

        # En-têtes et cellules du tableau de statut
        colonnes_statut = [
            ("ÉTAPE 1", "Ouverte", "#E5EEFF", "#3155B7"),
            ("ÉTAPE 2", "En cours", "#FFF0D6", "#A66A16"),
            ("ÉTAPE 3", "Terminée", "#DDF5E8", "#23804A")
        ]

        largeur_colonne = 190
        for index, (entete, statut, fond, couleur) in enumerate(colonnes_statut):
            x_col = 15 + index * (largeur_colonne + 12)

            ctk.CTkLabel(
                self.status_card,
                text=entete,
                font=("Arial", 9, "bold"),
                text_color="#8792A5"
            ).place(x=x_col, y=36)

            cellule = ctk.CTkFrame(
                self.status_card,
                width=largeur_colonne,
                height=27,
                corner_radius=5,
                fg_color=fond
            )
            cellule.place(x=x_col, y=55)
            cellule.pack_propagate(False)

            ctk.CTkLabel(
                cellule,
                text=statut,
                font=("Arial", 10, "bold" if statut == "En cours" else "normal"),
                text_color=couleur
            ).place(relx=0.5, rely=0.5, anchor="center")

        # ==================================================
        # TABLEAU : DESCRIPTION DU TRAVAIL EFFECTUÉ
        # ==================================================
        self.report_card = ctk.CTkFrame(
            self.right,
            height=115,
            corner_radius=10,
            fg_color="white"
        )
        self.report_card.place(x=25, y=485, relwidth=0.94)
        self.report_card.pack_propagate(False)

        ctk.CTkLabel(
            self.report_card,
            text="Compte rendu",
            font=("Arial", 14, "bold"),
            text_color="#202939"
        ).place(x=15, y=10)

        # En-tête du tableau
        ctk.CTkFrame(
            self.report_card,
            height=1,
            fg_color="#E5E9F0"
        ).place(x=15, y=39, relwidth=0.96)

        ctk.CTkLabel(
            self.report_card,
            text="DESCRIPTION DU TRAVAIL EFFECTUÉ",
            font=("Arial", 9, "bold"),
            text_color="#8792A5"
        ).place(x=20, y=48)

        ctk.CTkLabel(
            self.report_card,
            text="Diagnostic, réparation réalisée et remarques...",
            font=("Arial", 10),
            text_color="#202939",
            anchor="w",
            justify="left",
            wraplength=850
        ).place(x=20, y=75)

        # ==================================================
        # TABLEAU : HISTORIQUE
        # ==================================================
        self.history_card = ctk.CTkFrame(
            self.right,
            height=185,
            corner_radius=10,
            fg_color="white"
        )
        self.history_card.place(x=25, y=615, relwidth=0.94)
        self.history_card.pack_propagate(False)

        ctk.CTkLabel(
            self.history_card,
            text="Historique",
            font=("Arial", 14, "bold"),
            text_color="#202939"
        ).place(x=15, y=10)

        # Colonnes du tableau d'historique
        ctk.CTkFrame(
            self.history_card,
            height=30,
            corner_radius=4,
            fg_color="#F2F5FA"
        ).place(x=15, y=42, relwidth=0.96)

        ctk.CTkLabel(
            self.history_card,
            text="DATE / HEURE",
            font=("Arial", 9, "bold"),
            text_color="#596273"
        ).place(x=25, y=50)

        ctk.CTkLabel(
            self.history_card,
            text="ÉVÉNEMENT",
            font=("Arial", 9, "bold"),
            text_color="#596273"
        ).place(x=210, y=50)

        ctk.CTkLabel(
            self.history_card,
            text="INTERVENANT",
            font=("Arial", 9, "bold"),
            text_color="#596273"
        ).place(x=700, y=50)

        historique = [
            ("06.11.2026 10:05", "Statut changé : Ouverte → En cours", "Léa Martin"),
            ("06.11.2026 09:12", "Intervention créée · Statut : Ouverte", "Système")
        ]

        for index, (date_heure, evenement, intervenant) in enumerate(historique):
            y_ligne = 87 + index * 38

            ctk.CTkLabel(
                self.history_card,
                text=date_heure,
                font=("Arial", 9),
                text_color="#8792A5"
            ).place(x=25, y=y_ligne)

            ctk.CTkLabel(
                self.history_card,
                text=evenement,
                font=("Arial", 9),
                text_color="#202939",
                anchor="w"
            ).place(x=210, y=y_ligne)

            ctk.CTkLabel(
                self.history_card,
                text=intervenant,
                font=("Arial", 9),
                text_color="#202939"
            ).place(x=700, y=y_ligne)

            if index == 0:
                ctk.CTkFrame(
                    self.history_card,
                    height=1,
                    fg_color="#EEF0F4"
                ).place(x=15, y=y_ligne + 25, relwidth=0.96)

if __name__ == "__main__":
    app = DetailInterventionApp()
    app.mainloop()
