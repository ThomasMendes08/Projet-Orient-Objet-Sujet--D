
"""
Nom du fichier       : customer_modif_profile.py
Auteur               : Even
Date de création     : 09.12.2026
Date de modification : 09.12.2026
"""

import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("light")


class EditProfileApp(ctk.CTk):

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

        self.client = self.clients[0]

        # ==========================================
        # FENÊTRE PRINCIPALE
        # ==========================================

        self.title("ATELIER+ - Modifier Profil Client")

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
            fg_color="transparent",
            hover_color="#263650",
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
            fg_color="#344B78",
            hover_color="#405B8F",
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
        # CARTE MODIFICATION PROFIL
        # ==========================================

        self.profile_card = ctk.CTkFrame(
            self.right,
            width=516,
            height=724,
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
            text="Modifier votre compte Client",
            font=ctk.CTkFont(
                family="Arial",
                size=22,
                weight="bold"
            ),
            text_color="#202939"
        )

        self.title_label.place(
            x=40,
            y=38
        )

        # SOUS-TITRE

        self.subtitle = ctk.CTkLabel(
            self.profile_card,
            text="Veuillez saisir vos nouveaux identifiants pour continuer.",
            font=ctk.CTkFont(size=11),
            text_color="#8792A5"
        )

        self.subtitle.place(
            x=40,
            y=78
        )

        # ==========================================
        # IDENTIFIANT
        # ==========================================

        self.username_label = ctk.CTkLabel(
            self.profile_card,
            text="IDENTIFIANT",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.username_label.place(
            x=40,
            y=125
        )

        self.username_entry = ctk.CTkEntry(
            self.profile_card,
            width=436,
            height=42,
            corner_radius=6,
            border_width=1,
            border_color="#DCE3ED",
            fg_color="#FFFFFF",
            text_color="#202939",
            placeholder_text="Nom et prénom",
            placeholder_text_color="#8792A5",
            font=ctk.CTkFont(size=12)
        )

        self.username_entry.place(
            x=40,
            y=150
        )

        self.username_entry.insert(
            0,
            self.client["identifiant"]
        )

        # ==========================================
        # TÉLÉPHONE
        # ==========================================

        self.phone_label = ctk.CTkLabel(
            self.profile_card,
            text="TÉLÉPHONE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.phone_label.place(
            x=40,
            y=205
        )

        self.phone_entry = ctk.CTkEntry(
            self.profile_card,
            width=436,
            height=42,
            corner_radius=6,
            border_width=1,
            border_color="#DCE3ED",
            fg_color="#FFFFFF",
            text_color="#202939",
            placeholder_text="N° de téléphone",
            placeholder_text_color="#8792A5",
            font=ctk.CTkFont(size=12)
        )

        self.phone_entry.place(
            x=40,
            y=230
        )

        self.phone_entry.insert(
            0,
            self.client["telephone"]
        )

        # ==========================================
        # E-MAIL
        # ==========================================

        self.email_label = ctk.CTkLabel(
            self.profile_card,
            text="E-MAIL",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.email_label.place(
            x=40,
            y=285
        )

        self.email_entry = ctk.CTkEntry(
            self.profile_card,
            width=436,
            height=42,
            corner_radius=6,
            border_width=1,
            border_color="#DCE3ED",
            fg_color="#FFFFFF",
            text_color="#202939",
            placeholder_text="E-mail",
            placeholder_text_color="#8792A5",
            font=ctk.CTkFont(size=12)
        )

        self.email_entry.place(
            x=40,
            y=310
        )

        self.email_entry.insert(
            0,
            self.client["email"]
        )

        # ==========================================
        # MOT DE PASSE
        # ==========================================

        self.password_label = ctk.CTkLabel(
            self.profile_card,
            text="MOT DE PASSE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.password_label.place(
            x=40,
            y=365
        )

        self.password_entry = ctk.CTkEntry(
            self.profile_card,
            width=436,
            height=42,
            corner_radius=6,
            border_width=1,
            border_color="#DCE3ED",
            fg_color="#FFFFFF",
            text_color="#202939",
            placeholder_text="Nouveau mot de passe",
            placeholder_text_color="#8792A5",
            font=ctk.CTkFont(size=12)
        )

        self.password_entry.place(
            x=40,
            y=390
        )

        self.password_entry.insert(
            0,
            self.client["mot_de_passe"]
        )

        # ==========================================
        # CONFIRMATION DU MOT DE PASSE
        # ==========================================

        self.password_confirm_label = ctk.CTkLabel(
            self.profile_card,
            text="CONFIRMATION DU MOT DE PASSE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.password_confirm_label.place(
            x=40,
            y=465
        )

        self.password_confirm_entry = ctk.CTkEntry(
            self.profile_card,
            width=436,
            height=42,
            corner_radius=6,
            border_width=1,
            border_color="#DCE3ED",
            fg_color="#FFFFFF",
            text_color="#202939",
            placeholder_text="Confirmer le mot de passe",
            placeholder_text_color="#8792A5",
            show="•",
            font=ctk.CTkFont(size=12)
        )

        self.password_confirm_entry.place(
            x=40,
            y=490
        )

        # ==========================================
        # BOUTON ENREGISTRER
        # ==========================================

        self.save_button = ctk.CTkButton(
            self.profile_card,
            text="Enregistrer",
            width=436,
            height=46,
            corner_radius=7,
            fg_color="#3155B7",
            hover_color="#25449B",
            text_color="#FFFFFF",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        )

        self.save_button.place(
            x=40,
            y=560
        )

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

        self.separator.place(
            x=40,
            y=645
        )

        # ==========================================
        # INFORMATIONS
        # ==========================================

        self.info1 = ctk.CTkLabel(
            self.profile_card,
            text="Accès réservé aux comptes client autorisés.",
            font=ctk.CTkFont(size=10),
            text_color="#8792A5"
        )

        self.info1.place(
            x=40,
            y=670
        )

        self.info2 = ctk.CTkLabel(
            self.profile_card,
            text="Vos identifiants restent confidentiels.",
            font=ctk.CTkFont(size=10),
            text_color="#8792A5"
        )

        self.info2.place(
            x=40,
            y=695
        )

# ==========================================
# LANCEMENT DU PROGRAMME
# ==========================================

if __name__ == "__main__":

    app = EditProfileApp()
    app.mainloop()
