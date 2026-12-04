
"""
Nom du fichier       : customer_sign_in.py
Auteur               : Even
Date de création     : 15.01.2026
Date de modification : 23.01.2026
"""

# "834x570"

import customtkinter as ctk

ctk.set_appearance_mode("dark")


class LoginApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # === FENETRE PRINCIPALE ===

        self.title("ATELIER+ - Connexion")
        # DIMENSIONS DE LA FENÊTRE
        largeur = 1251
        hauteur = 855

        # CALCUL DE LA POSITION AU CENTRE DE L'ÉCRAN
        x = (self.winfo_screenwidth() - largeur) // 2
        y = (self.winfo_screenheight() - hauteur) // 2

        # APPLICATION DES DIMENSIONS ET DE LA POSITION
        self.geometry(f"{largeur}x{hauteur}+{x}+{y}")

        self.minsize(1251, 855)

        self.configure(fg_color="#F2F5FA")

        # === CONFIGURATION GRID ===

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        # ==================================================
        # PARTIE GAUCHE
        # ==================================================

        self.left = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#192235"
        )

        self.left.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        # LOGO

        self.logo = ctk.CTkLabel(
            self.left,
            text="ATELIER+",
            font=ctk.CTkFont(
                family="Arial",
                size=30,
                weight="bold"
            ),
            text_color="#FFFFFF"
        )

        self.logo.place(
            x=47,
            y=55
        )

        self.logo_subtitle = ctk.CTkLabel(
            self.left,
            text="GESTION DES RÉPARATIONS",
            font=ctk.CTkFont(size=12),
            text_color="#B8C0CE"
        )

        self.logo_subtitle.place(
            x=47,
            y=100
        )

        # TEXTE PRINCIPAL

        self.welcome_title = ctk.CTkLabel(
            self.left,
            text="Bienvenue dans\nATELIER+",
            font=ctk.CTkFont(
                family="Arial",
                size=25,
                weight="bold"
            ),
            text_color="#FFFFFF",
            justify="left"
        )

        self.welcome_title.place(
            x=47,
            y=292
        )

        # DESCRIPTION

        self.welcome_description = ctk.CTkLabel(
            self.left,
            text=(
                "Connectez-vous avec votre compte client\n"
                "pour voir vos appareils et interventions."
            ),
            font=ctk.CTkFont(size=11),
            text_color="#C5CBD5",
            justify="left"
        )

        self.welcome_description.place(
            x=47,
            y=354
        )

        # PIED DE PAGE

        self.footer = ctk.CTkLabel(
            self.left,
            text="ATELIER+  •  APPLICATION INTERNE",
            font=ctk.CTkFont(size=7),
            text_color="#AAB3C2"
        )

        self.footer.place(
            x=47,
            y=800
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

        # CARTE DE CONNEXION

        self.login_card = ctk.CTkFrame(
            self.right,
            width=480,
            height=640,
            corner_radius=14,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#DCE3ED"
        )

        self.login_card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        self.login_card.pack_propagate(False)

        # ==================================================
        # TITRE
        # ==================================================

        self.title_label = ctk.CTkLabel(
            self.login_card,
            text="Créer votre compte Client",
            font=ctk.CTkFont(
                family="Arial",
                size=22,
                weight="bold"
            ),
            text_color="#202939"
        )

        self.title_label.place(
            x=35,
            y=35
        )

        self.subtitle = ctk.CTkLabel(
            self.login_card,
            text="Veuillez saisir vos identifiants pour continuer.",
            font=ctk.CTkFont(size=12),
            text_color="#8792A5"
        )

        self.subtitle.place(
            x=35,
            y=75
        )

        # ==================================================
        # IDENTIFIANT
        # ==================================================

        self.username_label = ctk.CTkLabel(
            self.login_card,
            text="IDENTIFIANT",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.username_label.place(
            x=35,
            y=115
        )

        self.username_entry = ctk.CTkEntry(
            self.login_card,
            width=410,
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
            x=35,
            y=140
        )

        # ==================================================
        # TÉLÉPHONE
        # ==================================================

        self.phone_label = ctk.CTkLabel(
            self.login_card,
            text="TÉLÉPHONE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.phone_label.place(
            x=35,
            y=192
        )

        self.phone_entry = ctk.CTkEntry(
            self.login_card,
            width=410,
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
            x=35,
            y=217
        )

        # ==================================================
        # E-MAIL
        # ==================================================

        self.email_label = ctk.CTkLabel(
            self.login_card,
            text="E-MAIL",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.email_label.place(
            x=35,
            y=269
        )

        self.email_entry = ctk.CTkEntry(
            self.login_card,
            width=410,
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
            x=35,
            y=294
        )

        # ==================================================
        # MOT DE PASSE
        # ==================================================

        self.password_label = ctk.CTkLabel(
            self.login_card,
            text="MOT DE PASSE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.password_label.place(
            x=35,
            y=346
        )

        self.password_entry = ctk.CTkEntry(
            self.login_card,
            width=410,
            height=42,
            corner_radius=6,
            border_width=1,
            border_color="#DCE3ED",
            fg_color="#FFFFFF",
            text_color="#202939",
            placeholder_text="Mot de passe",
            placeholder_text_color="#8792A5",
            show="•",
            font=ctk.CTkFont(size=12)
        )

        self.password_entry.place(
            x=35,
            y=371
        )

        # ==================================================
        # CONFIRMATION DU MOT DE PASSE
        # ==================================================

        self.password_confirm_label = ctk.CTkLabel(
            self.login_card,
            text="CONFIRMATION DU MOT DE PASSE",
            font=ctk.CTkFont(size=11),
            text_color="#202939"
        )

        self.password_confirm_label.place(
            x=35,
            y=423
        )

        self.password_confirm_entry = ctk.CTkEntry(
            self.login_card,
            width=410,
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
            x=35,
            y=448
        )

        # ==================================================
        # BOUTON CONNEXION
        # ==================================================

        self.log = ctk.CTkButton(
            self.login_card,
            text="Log In",
            width=60,
            height=25,
            fg_color="transparent",
            hover_color="#E8EDF7",
            text_color="#3155B7",
            font=ctk.CTkFont(size=11, weight="bold")
        )

        self.log.place(
            x=385,
            y=490
        )

        self.login_button = ctk.CTkButton(
            self.login_card,
            text="Créer mon compte",
            width=410,
            height=44,
            corner_radius=7,
            fg_color="#3155B7",
            hover_color="#25449B",
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=13, weight="bold")
        )

        self.login_button.place(
            x=35,
            y=515
        )

        # ==================================================
        # SÉPARATEUR
        # ==================================================

        self.separator = ctk.CTkFrame(
            self.login_card,
            width=410,
            height=2,
            corner_radius=0,
            fg_color="#DCE3ED"
        )

        self.separator.place(
            x=35,
            y=575
        )

        # ==================================================
        # INFORMATIONS
        # ==================================================

        self.info1 = ctk.CTkLabel(
            self.login_card,
            text="Accès réservé aux comptes client autorisés.",
            font=ctk.CTkFont(size=10),
            text_color="#8792A5"
        )

        self.info1.place(
            x=35,
            y=580
        )

        self.info2 = ctk.CTkLabel(
            self.login_card,
            text="Vos identifiants restent confidentiels.",
            font=ctk.CTkFont(size=10),
            text_color="#8792A5"
        )

        self.info2.place(
            x=35,
            y=600
        )


if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()
