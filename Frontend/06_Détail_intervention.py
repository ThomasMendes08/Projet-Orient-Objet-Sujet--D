# Name: 02_Clients.py
# Author: Aaron Berclaz
# Date: 04.12.26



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


MENU = ["Vue d'ensemble", "Clients", "Appareils", "Techniciens",
        "Interventions", "Comptes admin"]


class DetailIntervention(ctk.CTk):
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

        self.selectionner("Interventions")

    def selectionner(self, nom):
        for n, btn in self.menu_buttons.items():
            btn.configure(fg_color=COL_SIDEBAR_ACTIVE if n == nom else "transparent")


app = DetailIntervention()
app.mainloop()
