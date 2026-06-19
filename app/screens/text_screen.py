import customtkinter as ctk


class TextScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        title = ctk.CTkLabel(
            self,
            text="Conversor de Texto",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(padx=40, pady=(45, 10), anchor="w")

        subtitle = ctk.CTkLabel(
            self,
            text="Formate textos rapidamente para redes sociais, sites e documentos.",
            font=ctk.CTkFont(size=16),
            text_color="#AAB4C3"
        )
        subtitle.pack(padx=40, pady=(0, 30), anchor="w")

        box = ctk.CTkFrame(self, corner_radius=18)
        box.pack(padx=40, pady=10, fill="both", expand=True)

        label = ctk.CTkLabel(
            box,
            text="Módulo em construção",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        label.pack(pady=(80, 10))

        info = ctk.CTkLabel(
            box,
            text="Vamos incluir maiúsculas, minúsculas, capitalização, limpeza e contagem.",
            font=ctk.CTkFont(size=15),
            text_color="#AAB4C3"
        )
        info.pack()