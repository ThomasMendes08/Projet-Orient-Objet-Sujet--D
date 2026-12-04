
import customtkinter as ctk


ctk.set_appearance_mode("light")


class AppareilsApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Configuration de la fenêtre
        self.title("ATELIER+ - Appareils")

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

        # =========================
        # MENU DE GAUCHE
        # =========================

        self.sidebar = ctk.CTkFrame(
            self,
            width=205,
            corner_radius=0,
            fg_color="#192235"
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Logo
        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="ATELIER+",
            font=("Arial", 20, "bold"),
            text_color="white"
        )
        self.logo.place(x=25, y=25)

        # Sous-titre
        self.logo_subtitle = ctk.CTkLabel(
            self.sidebar,
            text="GESTION DES RÉPARATIONS",
            font=("Arial", 8),
            text_color="#AAB4C5"
        )
        self.logo_subtitle.place(x=25, y=53)

        # Menu
        self.menu_label = ctk.CTkLabel(
            self.sidebar,
            text="MENU",
            font=("Arial", 9),
            text_color="#AAB4C5"
        )
        self.menu_label.place(x=25, y=90)

        # Bouton Appareils
        self.btn_appareils = ctk.CTkButton(
            self.sidebar,
            text="Appareils",
            width=155,
            height=38,
            corner_radius=5,
            fg_color="#344B78",
            hover_color="#405B8F",
            text_color="white",
            font=("Arial", 12),
            anchor="w"
        )
        self.btn_appareils.place(x=25, y=115)

        # Bouton Interventions
        self.btn_interventions = ctk.CTkButton(
            self.sidebar,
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
        self.btn_interventions.place(x=25, y=160)

        # Bouton Profil
        self.btn_profil = ctk.CTkButton(
            self.sidebar,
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
        self.btn_profil.place(x=25, y=205)

        # =========================
        # PARTIE DROITE
        # =========================

        self.content = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#F2F5FA"
        )
        self.content.grid(row=0, column=1, sticky="nsew")

        self.content.grid_columnconfigure(0, weight=1)

        # Titre
        self.titre = ctk.CTkLabel(
            self.content,
            text="Appareils",
            font=("Arial", 25, "bold"),
            text_color="#202939"
        )
        self.titre.place(x=30, y=25)

        # Description
        self.description = ctk.CTkLabel(
            self.content,
            text="Chacun des appareils ci-dessous vous appartient.",
            font=("Arial", 11),
            text_color="#8792A5"
        )
        self.description.place(x=30, y=65)

        # Titre du tableau
        self.table_titre = ctk.CTkLabel(
            self.content,
            text="Appareils enregistrés",
            font=("Arial", 15, "bold"),
            text_color="#202939"
        )
        self.table_titre.place(x=30, y=100)

        # =========================
        # TABLEAU
        # =========================

        self.table = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=8,
            border_width=1,
            border_color="#E5E9F0"
        )
        self.table.place(x=30, y=145, relwidth=0.92)

        # Colonnes
        colonnes = [
            ("APPAREIL", 0),
            ("N° DE SÉRIE", 1),
            ("PROPRIÉTAIRE", 2),
            ("ÉTAT", 3)
        ]

        largeurs = [0.25, 0.22, 0.25, 0.28]

        for i, (nom, colonne) in enumerate(colonnes):
            self.table.grid_columnconfigure(
                colonne,
                weight=1
            )

            label = ctk.CTkLabel(
                self.table,
                text=nom,
                font=("Arial", 10, "bold"),
                text_color="#8792A5",
                anchor="w"
            )
            label.grid(
                row=0,
                column=colonne,
                sticky="ew",
                padx=15,
                pady=12
            )

        # Données des appareils
        appareils = [
            ("MacBook Pro 14\"", "C02X_31K", "Camille Perrin", "En atelier"),
        ]

        for ligne, appareil in enumerate(appareils, start=1):

            nom, numero, proprietaire, etat = appareil

            # Ligne de séparation
            if ligne > 1:
                separateur = ctk.CTkFrame(
                    self.table,
                    height=1,
                    fg_color="#E5E9F0"
                )
                separateur.grid(
                    row=ligne,
                    column=0,
                    columnspan=4,
                    sticky="ew"
                )

            # Nom de l'appareil
            ctk.CTkLabel(
                self.table,
                text=nom,
                font=("Arial", 11),
                text_color="#202939",
                anchor="w"
            ).grid(
                row=ligne * 2 - 1,
                column=0,
                sticky="ew",
                padx=15,
                pady=10
            )

            # Numéro de série
            ctk.CTkLabel(
                self.table,
                text=numero,
                font=("Arial", 10),
                text_color="#8792A5",
                anchor="w"
            ).grid(
                row=ligne * 2 - 1,
                column=1,
                sticky="ew",
                padx=15,
                pady=10
            )

            # Propriétaire
            ctk.CTkLabel(
                self.table,
                text=proprietaire,
                font=("Arial", 10),
                text_color="#8792A5",
                anchor="w"
            ).grid(
                row=ligne * 2 - 1,
                column=2,
                sticky="ew",
                padx=15,
                pady=10
            )

            # État
            couleur = "#FFF0D6" if etat == "En atelier" else "#DDF2E5"
            texte_couleur = "#A66A16" if etat == "En atelier" else "#26734D"

            statut = ctk.CTkLabel(
                self.table,
                text=etat,
                width=105,
                height=27,
                corner_radius=5,
                fg_color=couleur,
                text_color=texte_couleur,
                font=("Arial", 10)
            )
            statut.grid(
                row=ligne * 2 - 1,
                column=3,
                sticky="w",
                padx=15,
                pady=7
            )


if __name__ == "__main__":
    app = AppareilsApp()
    app.mainloop()