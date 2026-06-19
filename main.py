import webbrowser
import customtkinter as ctk

from app.config import APP_SITE
from app.screens.home_screen import HomeScreen
from app.screens.qr_screen import QRScreen
from app.screens.whatsapp_screen import WhatsAppScreen
from app.screens.text_screen import TextScreen
from app.screens.image_screen import ImageScreen
from app.screens.site_screen import SiteScreen


class VortixMiniTools(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Vortix MiniTools")
        self.geometry("1100x700")
        self.minsize(1000, 620)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsw")
        self.sidebar.grid_rowconfigure(10, weight=1)

        self.logo_label = ctk.CTkLabel(
            self.sidebar,
            text="Vortix\nMiniTools",
            font=ctk.CTkFont(size=26, weight="bold"),
            justify="left"
        )
        self.logo_label.grid(row=0, column=0, padx=24, pady=(28, 20), sticky="w")

        self.subtitle_label = ctk.CTkLabel(
            self.sidebar,
            text="Ferramentas gratuitas\npara negócios digitais",
            font=ctk.CTkFont(size=13),
            text_color="#AAB4C3",
            justify="left"
        )
        self.subtitle_label.grid(row=1, column=0, padx=24, pady=(0, 24), sticky="w")

        self.btn_home = self.create_menu_button("Início", self.show_home)
        self.btn_qr = self.create_menu_button("QR Code", self.show_qr)
        self.btn_whatsapp = self.create_menu_button("Link WhatsApp", self.show_whatsapp)
        self.btn_text = self.create_menu_button("Conversor de Texto", self.show_text)
        self.btn_image = self.create_menu_button("Compressor de Imagens", self.show_image)
        self.btn_site = self.create_menu_button("Verificador de Site", self.show_site)

        self.btn_home.grid(row=2, column=0, padx=18, pady=6, sticky="ew")
        self.btn_qr.grid(row=3, column=0, padx=18, pady=6, sticky="ew")
        self.btn_whatsapp.grid(row=4, column=0, padx=18, pady=6, sticky="ew")
        self.btn_text.grid(row=5, column=0, padx=18, pady=6, sticky="ew")
        self.btn_image.grid(row=6, column=0, padx=18, pady=6, sticky="ew")
        self.btn_site.grid(row=7, column=0, padx=18, pady=6, sticky="ew")

        self.footer_author_label = ctk.CTkLabel(
            self.sidebar,
            text="Criado por VortixWeb",
            font=ctk.CTkFont(size=12),
            text_color="#7F8CA3",
            justify="left"
        )
        self.footer_author_label.grid(row=11, column=0, padx=24, pady=(0, 0), sticky="sw")

        self.footer_site_label = ctk.CTkLabel(
            self.sidebar,
            text="vortixweb.com.br",
            font=ctk.CTkFont(size=12, underline=True),
            text_color="#8FBFFF",
            cursor="hand2",
            justify="left"
        )
        self.footer_site_label.grid(row=12, column=0, padx=24, pady=(0, 24), sticky="sw")
        self.footer_site_label.bind("<Button-1>", self.open_vortix_site)

        self.content = ctk.CTkFrame(self, corner_radius=0)
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

        self.current_screen = None
        self.show_home()

    def open_vortix_site(self, event=None):
        webbrowser.open(APP_SITE)

    def create_menu_button(self, text, command):
        return ctk.CTkButton(
            self.sidebar,
            text=text,
            height=42,
            corner_radius=10,
            anchor="w",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=command
        )

    def clear_content(self):
        if self.current_screen is not None:
            self.current_screen.destroy()
            self.current_screen = None

    def set_screen(self, screen_class):
        self.clear_content()
        self.current_screen = screen_class(self.content)
        self.current_screen.grid(row=0, column=0, sticky="nsew")

    def show_home(self):
        self.set_screen(HomeScreen)

    def show_qr(self):
        self.set_screen(QRScreen)

    def show_whatsapp(self):
        self.set_screen(WhatsAppScreen)

    def show_text(self):
        self.set_screen(TextScreen)

    def show_image(self):
        self.set_screen(ImageScreen)

    def show_site(self):
        self.set_screen(SiteScreen)


if __name__ == "__main__":
    app = VortixMiniTools()
    app.mainloop()