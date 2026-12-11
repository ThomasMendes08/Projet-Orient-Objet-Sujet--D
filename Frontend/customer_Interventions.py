
"""
Nom du fichier       : customer_Interventions.py
Auteur               : Even
Date de création     : 07.12.2026
Date de modification : 07.12.2026
"""

import customtkinter as ctk


ctk.set_appearance_mode("light")


class InterventionsApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ==========================================
        # DONNÉES DES INTERVENTIONS
        # ==========================================

        self.interventions = [
            {
                "Référence": "INT-001",
                "appareil": "MacBook Pro",
                "client": "Camille Perrin",
                "technicien": "Léa Martin",
                "date": "06.11.2026",
                "statut":"En cours"
            }
        ]

        self.intervention = self.interventions[0]

        # === FENETRE PRINCIPALE ===

        self.title("ATELIER+ - Interventions")

        # DIMENSIONS DE LA FENÊTRE

        largeur = 1251
        hauteur = 855

        # CENTRAGE DE LA FENÊTRE

        x = (self.winfo_screenwidth() - largeur) // 2
        y = (self.winfo_screenheight() - hauteur) // 2

        self.geometry(f"{largeur}x{hauteur}+{x}+{y}")
        self.minsize(1251, 855)

        self.configure(fg_color="#F2F5FA")

        # === CONFIGURATION GRID ===

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ==================================================
        # PARTIE GAUCHE : BARRE LATERALE
        # ==================================================

        self.left = ctk.CTkFrame(
            self,
            width=205,
            corner_radius=0,
            fg_color="#192235"
        )

        self.left.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.left.grid_propagate(False)

        # LOGO

        self.logo = ctk.CTkLabel(
            self.left,
            text="ATELIER+",
            font=("Arial", 20, "bold"),
            text_color="white"
        )

        self.logo.place(
            x=25,
            y=25
        )

        # SOUS-TITRE

        self.logo_subtitle = ctk.CTkLabel(
            self.left,
            text="GESTION DES RÉPARATIONS",
            font=("Arial", 8),
            text_color="#AAB4C5"
        )

        self.logo_subtitle.place(
            x=25,
            y=53
        )

        # MENU

        self.menu_label = ctk.CTkLabel(
            self.left,
            text="MENU",
            font=("Arial", 9),
            text_color="#AAB4C5"
        )

        self.menu_label.place(
            x=25,
            y=90
        )

        # APPAREILS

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

        self.devices_button.place(
            x=25,
            y=115
        )

        # INTERVENTIONS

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

        self.interventions_button.place(
            x=25,
            y=160
        )

        # PROFIL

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

        self.profile_button.place(
            x=25,
            y=205
        )

        # ==================================================
        # PARTIE DROITE
        # ==================================================

        self.right = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#F2F5FA"
        )

        self.right.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.right.grid_columnconfigure(0, weight=1)

        # ==================================================
        # TITRE PRINCIPAL
        # ==================================================

        self.page_title = ctk.CTkLabel(
            self.right,
            text="Interventions",
            font=("Arial", 25, "bold"),
            text_color="#202939"
        )

        self.page_title.place(
            x=30,
            y=25
        )

        # DESCRIPTION

        self.page_description = ctk.CTkLabel(
            self.right,
            text="Consultez les interventions ouvertes, en cours et terminées.",
            font=("Arial", 11),
            text_color="#8792A5"
        )

        self.page_description.place(
            x=30,
            y=65
        )

        # ==================================================
        # BARRE DES ONGLETS
        # ==================================================

        self.tabs_frame = ctk.CTkFrame(
            self.right,
            height=45,
            corner_radius=8,
            fg_color="#FFFFFF"
        )

        self.tabs_frame.place(
            x=30,
            y=95,
            relwidth=0.92
        )

        self.tabs_frame.pack_propagate(False)

        # ONGLET TOUTES

        self.tab_all = ctk.CTkLabel(
            self.tabs_frame,
            text="Toutes",
            font=("Arial", 11, "bold"),
            text_color="#3155B7"
        )

        self.tab_all.place(
            x=15,
            y=13
        )

        # ONGLET OUVERTES

        self.tab_open = ctk.CTkLabel(
            self.tabs_frame,
            text="Ouvertes",
            font=("Arial", 11),
            text_color="#596273"
        )

        self.tab_open.place(
            x=130,
            y=13
        )

        # ONGLET EN COURS

        self.tab_progress = ctk.CTkLabel(
            self.tabs_frame,
            text="En cours",
            font=("Arial", 11),
            text_color="#596273"
        )

        self.tab_progress.place(
            x=250,
            y=13
        )

        # ONGLET TERMINEES

        self.tab_completed = ctk.CTkLabel(
            self.tabs_frame,
            text="Terminées",
            font=("Arial", 11),
            text_color="#596273"
        )

        self.tab_completed.place(
            x=370,
            y=13
        )

        # ==================================================
        # TITRE DE LA LISTE
        # ==================================================

        self.list_title = ctk.CTkLabel(
            self.right,
            text="Liste des interventions",
            font=("Arial", 15, "bold"),
            text_color="#202939"
        )

        self.list_title.place(
            x=30,
            y=155
        )

        # ==================================================
        # EN-TETES DU TABLEAU
        # ==================================================

        self.header_reference = ctk.CTkLabel(
            self.right,
            text="RÉFÉRENCE",
            font=("Arial", 10, "bold"),
            text_color="#8792A5"
        )

        self.header_reference.place(
            x=38,
            y=205
        )

        self.header_device = ctk.CTkLabel(
            self.right,
            text="APPAREIL",
            font=("Arial", 10, "bold"),
            text_color="#8792A5"
        )

        self.header_device.place(
            x=170,
            y=205
        )

        self.header_client = ctk.CTkLabel(
            self.right,
            text="CLIENT",
            font=("Arial", 10, "bold"),
            text_color="#8792A5"
        )

        self.header_client.place(
            x=340,
            y=205
        )

        self.header_technician = ctk.CTkLabel(
            self.right,
            text="TECHNICIEN",
            font=("Arial", 10, "bold"),
            text_color="#8792A5"
        )

        self.header_technician.place(
            x=540,
            y=205
        )

        self.header_date = ctk.CTkLabel(
            self.right,
            text="DATE",
            font=("Arial", 10, "bold"),
            text_color="#8792A5"
        )

        self.header_date.place(
            x=720,
            y=205
        )

        self.header_status = ctk.CTkLabel(
            self.right,
            text="STATUT",
            font=("Arial", 10, "bold"),
            text_color="#8792A5"
        )

        self.header_status.place(
            x=870,
            y=205
        )

        # ==================================================
        # LIGNE DU TABLEAU
        # ==================================================

        self.intervention_frame = ctk.CTkFrame(
            self.right,
            height=52,
            corner_radius=8,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#E5E9F0"
        )

        self.intervention_frame.place(
            x=30,
            y=235,
            relwidth=0.92
        )

        self.intervention_frame.pack_propagate(False)

        # REFERENCE

        self.reference = ctk.CTkLabel(
            self.intervention_frame,
            text=self.intervention["Référence"],
            font=("Arial", 11),
            text_color="#202939"
        )

        self.reference.place(
            x=8,
            y=15
        )

        # APPAREIL

        self.device = ctk.CTkLabel(
            self.intervention_frame,
            text=self.intervention["appareil"],
            font=("Arial", 10),
            text_color="#8792A5"
        )

        self.device.place(
            x=140,
            y=15
        )

        # CLIENT

        self.client = ctk.CTkLabel(
            self.intervention_frame,
            text=self.intervention["client"],
            font=("Arial", 10),
            text_color="#8792A5"
        )

        self.client.place(
            x=310,
            y=15
        )

        # TECHNICIEN

        self.technician = ctk.CTkLabel(
            self.intervention_frame,
            text=self.intervention["technicien"],
            font=("Arial", 10),
            text_color="#8792A5"
        )

        self.technician.place(
            x=510,
            y=15
        )

        # DATE

        self.date = ctk.CTkLabel(
            self.intervention_frame,
            text=self.intervention["date"],
            font=("Arial", 10),
            text_color="#8792A5"
        )

        self.date.place(
            x=690,
            y=15
        )

        # ==================================================
        # STATUT
        # ==================================================

        self.status_frame = ctk.CTkFrame(
            self.intervention_frame,
            width=80,
            height=30,
            corner_radius=5,
            fg_color="#FFF0D6"
        )

        self.status_frame.place(
            x=840,
            y=11
        )

        self.status_frame.pack_propagate(False)

        self.status = ctk.CTkLabel(
            self.status_frame,
            text=self.intervention["statut"],
            font=("Arial", 10),
            text_color="#A66A16"
        )

        self.status.place(
            x=10,
            y=0
        )


# ==================================================
# LANCEMENT DE L'APPLICATION
# ==================================================

if __name__ == "__main__":

    app = InterventionsApp()
    app.mainloop()