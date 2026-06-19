import webbrowser
import customtkinter as ctk

from app.config import APP_NAME, APP_VERSION, APP_AUTHOR, APP_SITE, APP_SLOGAN


class HomeScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        title = ctk.CTkLabel(
            self,
            text=APP_NAME,
            font=ctk.CTkFont(size=38, weight="bold")
        )
        title.grid(row=0, column=0, padx=40, pady=(45, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self,
            text=APP_SLOGAN,
            font=ctk.CTkFont(size=18),
            text_color="#AAB4C3"
        )
        subtitle.grid(row=1, column=0, padx=40, pady=(0, 35), sticky="w")

        cards_frame = ctk.CTkFrame(self, fg_color="transparent")
        cards_frame.grid(row=2, column=0, padx=40, pady=10, sticky="ew")
        cards_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.create_card(
            cards_frame,
            0,
            "QR Code",
            "Crie QR Codes para sites, WhatsApp, Pix, textos e contatos."
        )

        self.create_card(
            cards_frame,
            1,
            "Link WhatsApp",
            "Gere links profissionais com mensagem pronta para seus clientes."
        )

        self.create_card(
            cards_frame,
            2,
            "Imagens para Web",
            "Reduza imagens pesadas e deixe arquivos prontos para sites e redes."
        )

        info_box = ctk.CTkFrame(self, corner_radius=18)
        info_box.grid(row=3, column=0, padx=40, pady=35, sticky="nsew")
        info_box.grid_columnconfigure(0, weight=1)

        info_title = ctk.CTkLabel(
            info_box,
            text="Sobre este programa",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        info_title.grid(row=0, column=0, padx=28, pady=(26, 10), sticky="w")

        info_text = ctk.CTkLabel(
            info_box,
            text=(
                "O Vortix MiniTools reúne ferramentas simples e gratuitas para facilitar "
                "o dia a dia de empresas, lojas, prestadores de serviço e profissionais autônomos.\n\n"
                "A ideia é ajudar você a criar links, QR Codes, textos formatados, imagens mais leves "
                "e pequenas análises de sites em poucos cliques."
            ),
            font=ctk.CTkFont(size=15),
            text_color="#C8D0DC",
            justify="left",
            wraplength=760
        )
        info_text.grid(row=1, column=0, padx=28, pady=(0, 18), sticky="w")

        footer_frame = ctk.CTkFrame(info_box, fg_color="transparent")
        footer_frame.grid(row=2, column=0, padx=28, pady=(0, 26), sticky="w")

        footer_author = ctk.CTkLabel(
            footer_frame,
            text=f"{APP_AUTHOR} • ",
            font=ctk.CTkFont(size=13),
            text_color="#7F8CA3"
        )
        footer_author.pack(side="left")

        footer_site = ctk.CTkLabel(
            footer_frame,
            text=APP_SITE,
            font=ctk.CTkFont(size=13, underline=True),
            text_color="#8FBFFF",
            cursor="hand2"
        )
        footer_site.pack(side="left")
        footer_site.bind("<Button-1>", self.open_vortix_site)

        footer_version = ctk.CTkLabel(
            footer_frame,
            text=f" • Versão {APP_VERSION}",
            font=ctk.CTkFont(size=13),
            text_color="#7F8CA3"
        )
        footer_version.pack(side="left")

    def open_vortix_site(self, event=None):
        webbrowser.open(APP_SITE)

    def create_card(self, master, column, title, description):
        card = ctk.CTkFrame(master, corner_radius=18)
        card.grid(row=0, column=column, padx=10, pady=10, sticky="nsew")

        label_title = ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(size=18, weight="bold")
        )
        label_title.grid(row=0, column=0, padx=20, pady=(20, 8), sticky="w")

        label_desc = ctk.CTkLabel(
            card,
            text=description,
            font=ctk.CTkFont(size=14),
            text_color="#AAB4C3",
            justify="left",
            wraplength=230
        )
        label_desc.grid(row=1, column=0, padx=20, pady=(0, 22), sticky="w")