
"""
Nom du fichier       : customer_profile.py
Auteur               : Even
Date de création     : 09.12.2026
Date de modification : 09.12.2026
"""

import customtkinter as ctk

ctk.set_appearance_mode("light")


class ProfileApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ==========================================
        # DONNÉES DES CLIENTS
        # ==========================================

        self.clients = [
            {
                "identifiant": "Camille Perrin",
                "telephone": "079 123 45 67",
                "email": "camille@mail.ch",
                "mot_de_passe": "Pa$$w0rd"
            }
        ]

        # CLIENT ACTUEL

        self.client = self.clients[0]

        # ==========================================
        # FENÊTRE PRINCIPALE
        # ==========================================

        self.title("ATELIER+ - Profil Client")

        largeur = 1251
        hauteur = 855

        x = (self.winfo_screenwidth() - largeur) // 2
        y = (self.winfo_screenheight() - hauteur) // 2

        self.geometry(f"{largeur}x{hauteur}+{x}+{y}")
        self.minsize(1000, 700)

        self.configure(fg_color="#F2F5FA")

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

        # ==========================================
        # PARTIE DROITE
        # ==========================================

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

        # ==========================================
        # CARTE PROFIL
        # ==========================================

        self.profile_card = ctk.CTkFrame(
            self.right,
            width=516,
            height=612,
            corner_radius=14,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#DCE3ED"
        )

        self.profile_card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        self.profile_card.pack_propagate(False)

        # ==========================================
        # TITRE
        # ==========================================

        self.title_label = ctk.CTkLabel(
            self.profile_card,
            text="Votre Profil Client",
            font=ctk.CTkFont(
                family="Arial",
                size=22,
                weight="bold"
            ),
            text_color="#202939"
        )

        self.title_label.place(x=40, y=38)

        # SOUS-TITRE

        self.subtitle = ctk.CTkLabel(
            self.profile_card,
            text="Voici vos identifiants.",
            font=ctk.CTkFont(size=12),
            text_color="#8792A5"
        )

        self.subtitle.place(x=40, y=78)

        # ==========================================
        # IDENTIFIANT
        # ==========================================

        self.username_label = ctk.CTkLabel(
            self.profile_card,
            text="IDENTIFIANT",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.username_label.place(x=40, y=125)

        self.username_value = ctk.CTkLabel(
            self.profile_card,
            text=self.client["identifiant"],
            font=ctk.CTkFont(size=12),
            text_color="#8792A5"
        )

        self.username_value.place(x=52, y=163)

        # ==========================================
        # TÉLÉPHONE
        # ==========================================

        self.phone_label = ctk.CTkLabel(
            self.profile_card,
            text="TÉLÉPHONE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.phone_label.place(x=40, y=205)

        self.phone_value = ctk.CTkLabel(
            self.profile_card,
            text=self.client["telephone"],
            font=ctk.CTkFont(size=12),
            text_color="#8792A5"
        )

        self.phone_value.place(x=52, y=243)

        # ==========================================
        # E-MAIL
        # ==========================================

        self.email_label = ctk.CTkLabel(
            self.profile_card,
            text="E-MAIL",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.email_label.place(x=40, y=285)

        self.email_value = ctk.CTkLabel(
            self.profile_card,
            text=self.client["email"],
            font=ctk.CTkFont(size=12),
            text_color="#8792A5"
        )

        self.email_value.place(x=52, y=323)

        # ==========================================
        # MOT DE PASSE
        # ==========================================

        self.password_label = ctk.CTkLabel(
            self.profile_card,
            text="MOT DE PASSE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.password_label.place(x=40, y=365)

        self.password_value = ctk.CTkLabel(
            self.profile_card,
            text=self.client["mot_de_passe"],
            font=ctk.CTkFont(size=12),
            text_color="#8792A5"
        )

        self.password_value.place(x=52, y=403)

        # ==========================================
        # BOUTON MODIFIER
        # ==========================================

        self.edit_button = ctk.CTkButton(
            self.profile_card,
            text="Modifier",
            width=436,
            height=46,
            corner_radius=7,
            fg_color="#3155B7",
            hover_color="#25449B",
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=13, weight="bold")
        )

        self.edit_button.place(x=40, y=445)

        # ==========================================
        # SÉPARATEUR
        # ==========================================

        self.separator = ctk.CTkFrame(
            self.profile_card,
            width=436,
            height=2,
            corner_radius=0,
            fg_color="#DCE3ED"
        )

        self.separator.place(x=40, y=525)

        # ==========================================
        # INFORMATIONS
        # ==========================================

        self.info1 = ctk.CTkLabel(
            self.profile_card,
            text="Accès réservé aux comptes client autorisés.",
            font=ctk.CTkFont(size=10),
            text_color="#8792A5"
        )

        self.info1.place(x=40, y=555)

        self.info2 = ctk.CTkLabel(
            self.profile_card,
            text="Vos identifiants restent confidentiels.",
            font=ctk.CTkFont(size=10),
            text_color="#8792A5"
        )

        self.info2.place(x=40, y=580)

# ==========================================
# LANCEMENT DU PROGRAMME
# ==========================================

if __name__ == "__main__":

    app = ProfileApp()
    app.mainloop()
