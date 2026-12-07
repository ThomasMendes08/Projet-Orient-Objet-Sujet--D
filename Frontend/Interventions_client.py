
"""
Nom du fichier       : Interventions_client.py
Auteur               : Even
Date de création     : 07.12.2026
Date de modification : 07.12.2026
"""

import customtkinter as ctk


ctk.set_appearance_mode("light")


class InterventionsApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # === FENETRE PRINCIPALE ===

        self.title("ATELIER+ - Interventions")
        self.geometry("1136x752")
        self.minsize(900, 600)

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
            width=185,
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
            font=ctk.CTkFont(
                family="Arial",
                size=19,
                weight="bold"
            ),
            text_color="#FFFFFF"
        )

        self.logo.place(
            x=16,
            y=16
        )

        # SOUS-TITRE

        self.logo_subtitle = ctk.CTkLabel(
            self.left,
            text="GESTION DES RÉPARATIONS",
            font=ctk.CTkFont(size=8),
            text_color="#B8C0CE"
        )

        self.logo_subtitle.place(
            x=16,
            y=46
        )

        # MENU

        self.menu_label = ctk.CTkLabel(
            self.left,
            text="MENU",
            font=ctk.CTkFont(size=8),
            text_color="#B8C0CE"
        )

        self.menu_label.place(
            x=16,
            y=66
        )

        # APPAREILS

        self.devices_button = ctk.CTkButton(
            self.left,
            text="Appareils",
            width=153,
            height=32,
            corner_radius=5,
            fg_color="transparent",
            hover=False,
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=10),
            anchor="w"
        )

        self.devices_button.place(
            x=16,
            y=86
        )

        # INTERVENTIONS

        self.interventions_button = ctk.CTkButton(
            self.left,
            text="Interventions",
            width=153,
            height=32,
            corner_radius=5,
            fg_color="#354B78",
            hover=False,
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=10),
            anchor="w"
        )

        self.interventions_button.place(
            x=16,
            y=126
        )

        # PROFIL

        self.profile_button = ctk.CTkButton(
            self.left,
            text="Profil",
            width=153,
            height=32,
            corner_radius=5,
            fg_color="transparent",
            hover=False,
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=10),
            anchor="w"
        )

        self.profile_button.place(
            x=16,
            y=166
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

        # ==================================================
        # TITRE PRINCIPAL
        # ==================================================

        self.page_title = ctk.CTkLabel(
            self.right,
            text="Interventions",
            font=ctk.CTkFont(
                family="Arial",
                size=21,
                weight="bold"
            ),
            text_color="#202939"
        )

        self.page_title.place(
            x=23,
            y=22
        )

        # DESCRIPTION

        self.page_description = ctk.CTkLabel(
            self.right,
            text="Consultez les interventions ouvertes, en cours et terminées.",
            font=ctk.CTkFont(size=10),
            text_color="#8792A5"
        )

        self.page_description.place(
            x=23,
            y=65
        )

        # ==================================================
        # BARRE DES ONGLETS
        # ==================================================

        self.tabs_frame = ctk.CTkFrame(
            self.right,
            height=36,
            corner_radius=8,
            fg_color="#FFFFFF"
        )

        self.tabs_frame.place(
            x=23,
            y=91,
            relwidth=0.93
        )

        self.tabs_frame.pack_propagate(False)

        # ONGLET TOUTES

        self.tab_all = ctk.CTkLabel(
            self.tabs_frame,
            text="Toutes",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#3155B7"
        )

        self.tab_all.place(
            x=10,
            y=9
        )

        # ONGLET OUVERTES

        self.tab_open = ctk.CTkLabel(
            self.tabs_frame,
            text="Ouvertes",
            font=ctk.CTkFont(size=10),
            text_color="#596273"
        )

        self.tab_open.place(
            x=116,
            y=9
        )

        # ONGLET EN COURS

        self.tab_progress = ctk.CTkLabel(
            self.tabs_frame,
            text="En cours",
            font=ctk.CTkFont(size=10),
            text_color="#596273"
        )

        self.tab_progress.place(
            x=225,
            y=9
        )

        # ONGLET TERMINEES

        self.tab_completed = ctk.CTkLabel(
            self.tabs_frame,
            text="Terminées",
            font=ctk.CTkFont(size=10),
            text_color="#596273"
        )

        self.tab_completed.place(
            x=333,
            y=9
        )

        # ==================================================
        # TITRE DE LA LISTE
        # ==================================================

        self.list_title = ctk.CTkLabel(
            self.right,
            text="Liste des interventions",
            font=ctk.CTkFont(
                family="Arial",
                size=13,
                weight="bold"
            ),
            text_color="#202939"
        )

        self.list_title.place(
            x=23,
            y=143
        )

        # ==================================================
        # EN-TETES DU TABLEAU
        # ==================================================

        self.header_reference = ctk.CTkLabel(
            self.right,
            text="RÉFÉRENCE",
            font=ctk.CTkFont(size=8, weight="bold"),
            text_color="#727D8D"
        )

        self.header_reference.place(
            x=30,
            y=180
        )

        self.header_device = ctk.CTkLabel(
            self.right,
            text="APPAREIL",
            font=ctk.CTkFont(size=8, weight="bold"),
            text_color="#727D8D"
        )

        self.header_device.place(
            x=130,
            y=180
        )

        self.header_client = ctk.CTkLabel(
            self.right,
            text="CLIENT",
            font=ctk.CTkFont(size=8, weight="bold"),
            text_color="#727D8D"
        )

        self.header_client.place(
            x=265,
            y=180
        )

        self.header_technician = ctk.CTkLabel(
            self.right,
            text="TECHNICIEN",
            font=ctk.CTkFont(size=8, weight="bold"),
            text_color="#727D8D"
        )

        self.header_technician.place(
            x=415,
            y=180
        )

        self.header_date = ctk.CTkLabel(
            self.right,
            text="DATE",
            font=ctk.CTkFont(size=8, weight="bold"),
            text_color="#727D8D"
        )

        self.header_date.place(
            x=548,
            y=180
        )

        self.header_status = ctk.CTkLabel(
            self.right,
            text="STATUT",
            font=ctk.CTkFont(size=8, weight="bold"),
            text_color="#727D8D"
        )

        self.header_status.place(
            x=656,
            y=180
        )

        # ==================================================
        # LIGNE DU TABLEAU
        # ==================================================

        self.intervention_frame = ctk.CTkFrame(
            self.right,
            height=39,
            corner_radius=7,
            fg_color="#FFFFFF"
        )

        self.intervention_frame.place(
            x=23,
            y=205,
            relwidth=0.93
        )

        self.intervention_frame.pack_propagate(False)

        # REFERENCE

        self.reference = ctk.CTkLabel(
            self.intervention_frame,
            text="INT-041",
            font=ctk.CTkFont(size=9),
            text_color="#202939"
        )

        self.reference.place(
            x=7,
            y=9
        )

        # APPAREIL

        self.device = ctk.CTkLabel(
            self.intervention_frame,
            text="MacBook Pro",
            font=ctk.CTkFont(size=9),
            text_color="#727D8D"
        )

        self.device.place(
            x=107,
            y=9
        )

        # CLIENT

        self.client = ctk.CTkLabel(
            self.intervention_frame,
            text="Camille Perrin",
            font=ctk.CTkFont(size=9),
            text_color="#727D8D"
        )

        self.client.place(
            x=242,
            y=9
        )

        # TECHNICIEN

        self.technician = ctk.CTkLabel(
            self.intervention_frame,
            text="Léa Martin",
            font=ctk.CTkFont(size=9),
            text_color="#727D8D"
        )

        self.technician.place(
            x=392,
            y=9
        )

        # DATE

        self.date = ctk.CTkLabel(
            self.intervention_frame,
            text="06.11.2026",
            font=ctk.CTkFont(size=9),
            text_color="#727D8D"
        )

        self.date.place(
            x=525,
            y=9
        )

        # ==================================================
        # STATUT
        # ==================================================

        self.status_frame = ctk.CTkFrame(
            self.intervention_frame,
            width=87,
            height=23,
            corner_radius=5,
            fg_color="#FFF0D4"
        )

        self.status_frame.place(
            x=632,
            y=8
        )

        self.status_frame.pack_propagate(False)

        self.status = ctk.CTkLabel(
            self.status_frame,
            text="En cours",
            font=ctk.CTkFont(size=9),
            text_color="#95651B"
        )

        self.status.place(
            x=6,
            y=3
        )


# ==================================================
# LANCEMENT DE L'APPLICATION
# ==================================================

if __name__ == "__main__":

    app = InterventionsApp()
    app.mainloop()
