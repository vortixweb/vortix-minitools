import os
from tkinter import filedialog

import customtkinter as ctk
import qrcode
from PIL import Image


class QRScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        self.qr_image = None
        self.qr_preview = None
        self.last_saved_path = ""

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.scroll = ctk.CTkScrollableFrame(
            self,
            corner_radius=0,
            fg_color="transparent"
        )
        self.scroll.grid(row=0, column=0, sticky="nsew")
        self.scroll.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            self.scroll,
            text="Gerador de QR Code",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.grid(row=0, column=0, padx=40, pady=(35, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self.scroll,
            text="Crie QR Codes para sites, textos, WhatsApp, Pix e contatos.",
            font=ctk.CTkFont(size=16),
            text_color="#AAB4C3"
        )
        subtitle.grid(row=1, column=0, padx=40, pady=(0, 20), sticky="w")

        main_box = ctk.CTkFrame(self.scroll, corner_radius=18)
        main_box.grid(row=2, column=0, padx=40, pady=(0, 35), sticky="nsew")
        main_box.grid_columnconfigure(0, weight=1)
        main_box.grid_columnconfigure(1, weight=1)

        form_box = ctk.CTkFrame(main_box, fg_color="transparent")
        form_box.grid(row=0, column=0, padx=28, pady=28, sticky="nsew")
        form_box.grid_columnconfigure(0, weight=1)

        preview_box = ctk.CTkFrame(main_box, corner_radius=16)
        preview_box.grid(row=0, column=1, padx=(0, 28), pady=28, sticky="nsew")
        preview_box.grid_columnconfigure(0, weight=1)

        type_label = ctk.CTkLabel(
            form_box,
            text="Tipo de QR Code",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        type_label.grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.qr_type = ctk.CTkOptionMenu(
            form_box,
            values=[
                "Site ou link",
                "Texto livre",
                "WhatsApp",
                "E-mail",
                "Pix copia e cola"
            ],
            height=42,
            command=self.on_type_change
        )
        self.qr_type.grid(row=1, column=0, sticky="ew", pady=(0, 18))
        self.qr_type.set("Site ou link")

        data_label = ctk.CTkLabel(
            form_box,
            text="Conteúdo do QR Code",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        data_label.grid(row=2, column=0, sticky="w", pady=(0, 8))

        self.data_textbox = ctk.CTkTextbox(
            form_box,
            height=145,
            corner_radius=12
        )
        self.data_textbox.grid(row=3, column=0, sticky="ew", pady=(0, 14))
        self.data_textbox.insert("1.0", "https://vortixweb.com.br")

        self.help_label = ctk.CTkLabel(
            form_box,
            text="Digite o link completo. Ex: https://vortixweb.com.br",
            font=ctk.CTkFont(size=13),
            text_color="#7F8CA3",
            justify="left",
            wraplength=420
        )
        self.help_label.grid(row=4, column=0, sticky="w", pady=(0, 14))

        self.generate_button = ctk.CTkButton(
            form_box,
            text="Gerar QR Code",
            height=42,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.generate_qr
        )
        self.generate_button.grid(row=5, column=0, sticky="ew", pady=(4, 10))

        self.save_button = ctk.CTkButton(
            form_box,
            text="Salvar como PNG",
            height=42,
            state="disabled",
            command=self.save_qr
        )
        self.save_button.grid(row=6, column=0, sticky="ew", pady=(0, 10))

        self.clear_button = ctk.CTkButton(
            form_box,
            text="Limpar",
            height=40,
            fg_color="#3A3A3A",
            hover_color="#4A4A4A",
            command=self.clear_fields
        )
        self.clear_button.grid(row=7, column=0, sticky="ew")

        preview_title = ctk.CTkLabel(
            preview_box,
            text="Pré-visualização",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        preview_title.grid(row=0, column=0, padx=24, pady=(24, 12), sticky="w")

        self.preview_frame = ctk.CTkFrame(
            preview_box,
            width=280,
            height=280,
            corner_radius=18,
            fg_color="#FFFFFF"
        )
        self.preview_frame.grid(row=1, column=0, padx=24, pady=(0, 16))
        self.preview_frame.grid_propagate(False)
        self.preview_frame.grid_columnconfigure(0, weight=1)
        self.preview_frame.grid_rowconfigure(0, weight=1)

        self.preview_label = None
        self.create_placeholder_preview()

        self.status_label = ctk.CTkLabel(
            preview_box,
            text="Preencha o conteúdo e clique em gerar.",
            font=ctk.CTkFont(size=13),
            text_color="#7F8CA3",
            justify="left",
            wraplength=330
        )
        self.status_label.grid(row=2, column=0, padx=24, pady=(0, 16), sticky="w")

        tip_box = ctk.CTkFrame(preview_box, corner_radius=12, fg_color="#1E293B")
        tip_box.grid(row=3, column=0, padx=24, pady=(0, 24), sticky="ew")

        tip_text = ctk.CTkLabel(
            tip_box,
            text=(
                "Dica VortixWeb:\n"
                "Use QR Codes em cartões, etiquetas, cardápios, recepção, embalagens, "
                "catálogos e posts impressos."
            ),
            font=ctk.CTkFont(size=13),
            text_color="#C8D0DC",
            justify="left",
            wraplength=310
        )
        tip_text.pack(padx=16, pady=14, anchor="w")

    def destroy_preview_label(self):
        if self.preview_label is not None:
            self.preview_label.destroy()
            self.preview_label = None

    def create_placeholder_preview(self):
        self.destroy_preview_label()

        self.preview_label = ctk.CTkLabel(
            self.preview_frame,
            text="QR Code\naparecerá aqui",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#111827",
            justify="center",
            image=None
        )
        self.preview_label.grid(row=0, column=0, sticky="nsew")

    def create_image_preview(self, preview_image):
        self.destroy_preview_label()

        self.qr_preview = ctk.CTkImage(
            light_image=preview_image,
            dark_image=preview_image,
            size=(240, 240)
        )

        self.preview_label = ctk.CTkLabel(
            self.preview_frame,
            text="",
            image=self.qr_preview
        )
        self.preview_label.grid(row=0, column=0, sticky="nsew")

    def on_type_change(self, selected_type):
        self.data_textbox.delete("1.0", "end")

        if selected_type == "Site ou link":
            self.data_textbox.insert("1.0", "https://vortixweb.com.br")
            help_text = "Digite o link completo. Ex: https://vortixweb.com.br"

        elif selected_type == "Texto livre":
            self.data_textbox.insert("1.0", "Digite seu texto aqui.")
            help_text = "Digite qualquer texto que você queira transformar em QR Code."

        elif selected_type == "WhatsApp":
            self.data_textbox.insert(
                "1.0",
                "https://wa.me/5519999998888?text=Olá! Gostaria de mais informações."
            )
            help_text = "Cole aqui um link do WhatsApp. Você pode gerar no módulo Link WhatsApp."

        elif selected_type == "E-mail":
            self.data_textbox.insert(
                "1.0",
                "mailto:contato@vortixweb.com.br?subject=Contato&body=Olá, gostaria de mais informações."
            )
            help_text = "Use o formato mailto:email@dominio.com?subject=Assunto&body=Mensagem"

        else:
            self.data_textbox.insert("1.0", "Cole aqui o código Pix copia e cola.")
            help_text = "Cole o código Pix copia e cola gerado pelo seu banco."

        self.help_label.configure(text=help_text)
        self.reset_preview()

    def generate_qr(self):
        content = self.data_textbox.get("1.0", "end").strip()

        if not content:
            self.show_status("Digite algum conteúdo para gerar o QR Code.", error=True)
            return

        try:
            qr = qrcode.QRCode(
                version=None,
                error_correction=qrcode.constants.ERROR_CORRECT_M,
                box_size=10,
                border=4
            )
            qr.add_data(content)
            qr.make(fit=True)

            self.qr_image = qr.make_image(
                fill_color="black",
                back_color="white"
            ).convert("RGB")

            preview_image = self.qr_image.resize((240, 240), Image.Resampling.LANCZOS)

            self.create_image_preview(preview_image)

            self.save_button.configure(state="normal")
            self.show_status("QR Code gerado com sucesso.", error=False)

        except Exception as error:
            self.show_status(f"Erro ao gerar QR Code: {error}", error=True)

    def save_qr(self):
        if self.qr_image is None:
            self.show_status("Gere um QR Code antes de salvar.", error=True)
            return

        file_path = filedialog.asksaveasfilename(
            title="Salvar QR Code",
            defaultextension=".png",
            filetypes=[("Imagem PNG", "*.png")],
            initialfile="qrcode_vortix.png"
        )

        if not file_path:
            return

        try:
            self.qr_image.save(file_path)
            self.last_saved_path = file_path
            file_name = os.path.basename(file_path)
            self.show_status(f"QR Code salvo com sucesso: {file_name}", error=False)

        except Exception as error:
            self.show_status(f"Erro ao salvar imagem: {error}", error=True)

    def clear_fields(self):
        self.qr_type.set("Site ou link")

        self.data_textbox.delete("1.0", "end")
        self.data_textbox.insert("1.0", "https://vortixweb.com.br")

        self.help_label.configure(
            text="Digite o link completo. Ex: https://vortixweb.com.br"
        )

        self.reset_preview()

        self.show_status(
            "Campos limpos. Preencha o conteúdo para gerar um novo QR Code.",
            error=False
        )

    def reset_preview(self):
        self.qr_image = None
        self.qr_preview = None
        self.create_placeholder_preview()
        self.save_button.configure(state="disabled")

    def show_status(self, message, error=False):
        color = "#FF6B6B" if error else "#7ED957"
        self.status_label.configure(text=message, text_color=color)