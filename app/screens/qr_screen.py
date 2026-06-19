import customtkinter as ctk


class QRScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        title = ctk.CTkLabel(
            self,
            text="Gerador de QR Code",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(padx=40, pady=(45, 10), anchor="w")

        subtitle = ctk.CTkLabel(
            self,
            text="Crie QR Codes para links, textos, WhatsApp, Pix e muito mais.",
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
            text="Na próxima etapa vamos gerar o QR Code e salvar como imagem PNG.",
            font=ctk.CTkFont(size=15),
            text_color="#AAB4C3"
        )
        info.pack()