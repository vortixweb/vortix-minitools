import os
from tkinter import filedialog

import customtkinter as ctk
from PIL import Image


class ImageScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        self.selected_image_path = ""
        self.original_image = None
        self.original_size_bytes = 0
        self.optimized_size_bytes = 0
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
            text="Compressor de Imagens",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.grid(row=0, column=0, padx=40, pady=(35, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self.scroll,
            text="Reduza imagens pesadas para sites, catálogos, WhatsApp e redes sociais.",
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

        result_box = ctk.CTkFrame(main_box, corner_radius=16)
        result_box.grid(row=0, column=1, padx=(0, 28), pady=28, sticky="nsew")
        result_box.grid_columnconfigure(0, weight=1)

        self.create_form(form_box)
        self.create_result(result_box)

    def create_form(self, master):
        section_title = ctk.CTkLabel(
            master,
            text="Imagem e configurações",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        section_title.grid(row=0, column=0, sticky="w", pady=(0, 18))

        select_button = ctk.CTkButton(
            master,
            text="Selecionar imagem",
            height=42,
            command=self.select_image
        )
        select_button.grid(row=1, column=0, sticky="ew", pady=(0, 14))

        self.file_label = ctk.CTkLabel(
            master,
            text="Nenhuma imagem selecionada.",
            font=ctk.CTkFont(size=13),
            text_color="#AAB4C3",
            justify="left",
            wraplength=420
        )
        self.file_label.grid(row=2, column=0, sticky="w", pady=(0, 18))

        format_label = ctk.CTkLabel(
            master,
            text="Formato de saída",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        format_label.grid(row=3, column=0, sticky="w", pady=(0, 8))

        self.format_option = ctk.CTkOptionMenu(
            master,
            values=["JPG", "PNG", "WEBP"],
            height=42,
            command=self.on_format_change
        )
        self.format_option.grid(row=4, column=0, sticky="ew", pady=(0, 16))
        self.format_option.set("JPG")

        quality_label = ctk.CTkLabel(
            master,
            text="Qualidade",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        quality_label.grid(row=5, column=0, sticky="w", pady=(0, 8))

        self.quality_option = ctk.CTkOptionMenu(
            master,
            values=[
                "Alta - 90%",
                "Média - 75%",
                "Leve - 60%",
                "Máxima compressão - 45%"
            ],
            height=42
        )
        self.quality_option.grid(row=6, column=0, sticky="ew", pady=(0, 16))
        self.quality_option.set("Média - 75%")

        resize_label = ctk.CTkLabel(
            master,
            text="Redimensionamento",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        resize_label.grid(row=7, column=0, sticky="w", pady=(0, 8))

        self.resize_option = ctk.CTkOptionMenu(
            master,
            values=[
                "Manter tamanho original",
                "Largura máxima 1920 px",
                "Largura máxima 1280 px",
                "Largura máxima 1080 px",
                "Largura máxima 800 px"
            ],
            height=42
        )
        self.resize_option.grid(row=8, column=0, sticky="ew", pady=(0, 16))
        self.resize_option.set("Largura máxima 1280 px")

        name_label = ctk.CTkLabel(
            master,
            text="Nome sugerido do arquivo",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        name_label.grid(row=9, column=0, sticky="w", pady=(0, 8))

        self.filename_entry = ctk.CTkEntry(
            master,
            placeholder_text="Ex: imagem_otimizada",
            height=40
        )
        self.filename_entry.grid(row=10, column=0, sticky="ew", pady=(0, 18))
        self.filename_entry.insert(0, "imagem_otimizada")

        compress_button = ctk.CTkButton(
            master,
            text="Comprimir e salvar",
            height=44,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.compress_image
        )
        compress_button.grid(row=11, column=0, sticky="ew", pady=(4, 10))

        clear_button = ctk.CTkButton(
            master,
            text="Limpar",
            height=40,
            fg_color="#3A3A3A",
            hover_color="#4A4A4A",
            command=self.clear_all
        )
        clear_button.grid(row=12, column=0, sticky="ew")

    def create_result(self, master):
        title = ctk.CTkLabel(
            master,
            text="Resultado",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.grid(row=0, column=0, padx=24, pady=(24, 12), sticky="w")

        self.info_label = ctk.CTkLabel(
            master,
            text=(
                "Selecione uma imagem para ver os detalhes.\n\n"
                "Formatos aceitos:\n"
                "• JPG\n"
                "• JPEG\n"
                "• PNG\n"
                "• WEBP"
            ),
            font=ctk.CTkFont(size=14),
            text_color="#C8D0DC",
            justify="left",
            wraplength=360
        )
        self.info_label.grid(row=1, column=0, padx=24, pady=(0, 18), sticky="w")

        self.stats_box = ctk.CTkFrame(master, corner_radius=12, fg_color="#1E293B")
        self.stats_box.grid(row=2, column=0, padx=24, pady=(0, 18), sticky="ew")
        self.stats_box.grid_columnconfigure(0, weight=1)

        self.stats_label = ctk.CTkLabel(
            self.stats_box,
            text="Nenhuma compressão realizada ainda.",
            font=ctk.CTkFont(size=13),
            text_color="#C8D0DC",
            justify="left",
            wraplength=330
        )
        self.stats_label.grid(row=0, column=0, padx=16, pady=14, sticky="w")

        tip_box = ctk.CTkFrame(master, corner_radius=12, fg_color="#1E293B")
        tip_box.grid(row=3, column=0, padx=24, pady=(0, 18), sticky="ew")

        tip_text = ctk.CTkLabel(
            tip_box,
            text=(
                "Dica VortixWeb:\n"
                "Imagens mais leves ajudam sites a carregar mais rápido, "
                "melhoram a experiência do visitante e reduzem consumo de dados."
            ),
            font=ctk.CTkFont(size=13),
            text_color="#C8D0DC",
            justify="left",
            wraplength=330
        )
        tip_text.pack(padx=16, pady=14, anchor="w")

        self.status_label = ctk.CTkLabel(
            master,
            text="Aguardando seleção de imagem.",
            font=ctk.CTkFont(size=13),
            text_color="#7F8CA3",
            justify="left",
            wraplength=350
        )
        self.status_label.grid(row=4, column=0, padx=24, pady=(0, 24), sticky="w")

    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Selecionar imagem",
            filetypes=[
                ("Imagens", "*.jpg *.jpeg *.png *.webp"),
                ("JPG", "*.jpg *.jpeg"),
                ("PNG", "*.png"),
                ("WEBP", "*.webp")
            ]
        )

        if not file_path:
            return

        try:
            image = Image.open(file_path)

            self.selected_image_path = file_path
            self.original_image = image.copy()
            self.original_size_bytes = os.path.getsize(file_path)

            file_name = os.path.basename(file_path)
            width, height = self.original_image.size
            size_text = self.format_size(self.original_size_bytes)

            self.file_label.configure(
                text=f"Selecionada: {file_name}"
            )

            self.info_label.configure(
                text=(
                    f"Arquivo: {file_name}\n"
                    f"Dimensões: {width} x {height} px\n"
                    f"Tamanho original: {size_text}\n"
                    f"Modo da imagem: {self.original_image.mode}"
                )
            )

            base_name = os.path.splitext(file_name)[0]
            self.filename_entry.delete(0, "end")
            self.filename_entry.insert(0, f"{base_name}_otimizada")

            self.stats_label.configure(
                text="Imagem carregada. Escolha as opções e clique em comprimir."
            )

            self.show_status("Imagem selecionada com sucesso.", error=False)

        except Exception as error:
            self.show_status(f"Erro ao abrir imagem: {error}", error=True)

    def on_format_change(self, selected_format):
        if selected_format == "PNG":
            self.quality_option.configure(state="disabled")
            self.show_status("PNG preserva qualidade, mas pode comprimir menos.", error=False)
        else:
            self.quality_option.configure(state="normal")

    def get_quality_value(self):
        selected = self.quality_option.get()

        if "90" in selected:
            return 90

        if "75" in selected:
            return 75

        if "60" in selected:
            return 60

        if "45" in selected:
            return 45

        return 75

    def get_max_width(self):
        selected = self.resize_option.get()

        if "1920" in selected:
            return 1920

        if "1280" in selected:
            return 1280

        if "1080" in selected:
            return 1080

        if "800" in selected:
            return 800

        return None

    def create_safe_filename(self, text):
        text = text.strip().lower()

        replacements = {
            "á": "a",
            "à": "a",
            "ã": "a",
            "â": "a",
            "ä": "a",
            "é": "e",
            "è": "e",
            "ê": "e",
            "ë": "e",
            "í": "i",
            "ì": "i",
            "î": "i",
            "ï": "i",
            "ó": "o",
            "ò": "o",
            "õ": "o",
            "ô": "o",
            "ö": "o",
            "ú": "u",
            "ù": "u",
            "û": "u",
            "ü": "u",
            "ç": "c",
            "ñ": "n"
        }

        for original, replacement in replacements.items():
            text = text.replace(original, replacement)

        text = re_sub_filename(text)

        if not text:
            text = "imagem_otimizada"

        return text

    def compress_image(self):
        if self.original_image is None:
            self.show_status("Selecione uma imagem primeiro.", error=True)
            return

        output_format = self.format_option.get()
        quality = self.get_quality_value()
        max_width = self.get_max_width()

        filename = self.filename_entry.get().strip()

        if not filename:
            filename = "imagem_otimizada"

        safe_name = self.create_safe_filename(filename)
        extension = output_format.lower()

        if output_format == "JPG":
            extension = "jpg"

        suggested_filename = f"{safe_name}.{extension}"

        file_path = filedialog.asksaveasfilename(
            title="Salvar imagem otimizada",
            defaultextension=f".{extension}",
            filetypes=[(f"Imagem {output_format}", f"*.{extension}")],
            initialfile=suggested_filename
        )

        if not file_path:
            return

        try:
            image = self.original_image.copy()

            image = self.resize_image_if_needed(image, max_width)
            image = self.prepare_image_for_format(image, output_format)

            save_kwargs = {}

            if output_format in ["JPG", "WEBP"]:
                save_kwargs["quality"] = quality
                save_kwargs["optimize"] = True

            if output_format == "PNG":
                save_kwargs["optimize"] = True

            pil_format = "JPEG" if output_format == "JPG" else output_format

            image.save(file_path, pil_format, **save_kwargs)

            optimized_size = os.path.getsize(file_path)
            self.optimized_size_bytes = optimized_size
            self.last_saved_path = file_path

            self.update_result_after_save(file_path, image)

            self.show_status("Imagem otimizada e salva com sucesso.", error=False)

        except Exception as error:
            self.show_status(f"Erro ao comprimir imagem: {error}", error=True)

    def resize_image_if_needed(self, image, max_width):
        if max_width is None:
            return image

        width, height = image.size

        if width <= max_width:
            return image

        new_width = max_width
        new_height = int((new_width / width) * height)

        return image.resize((new_width, new_height), Image.Resampling.LANCZOS)

    def prepare_image_for_format(self, image, output_format):
        if output_format == "JPG":
            if image.mode in ("RGBA", "LA", "P"):
                background = Image.new("RGB", image.size, (255, 255, 255))

                if image.mode == "P":
                    image = image.convert("RGBA")

                background.paste(image, mask=image.split()[-1] if image.mode == "RGBA" else None)
                return background

            return image.convert("RGB")

        if output_format == "PNG":
            return image

        if output_format == "WEBP":
            if image.mode not in ("RGB", "RGBA"):
                return image.convert("RGB")

            return image

        return image

    def update_result_after_save(self, file_path, image):
        file_name = os.path.basename(file_path)
        original_text = self.format_size(self.original_size_bytes)
        optimized_text = self.format_size(self.optimized_size_bytes)

        if self.original_size_bytes > 0:
            reduction = 100 - ((self.optimized_size_bytes / self.original_size_bytes) * 100)
        else:
            reduction = 0

        width, height = image.size

        self.stats_label.configure(
            text=(
                f"Arquivo salvo: {file_name}\n"
                f"Dimensões finais: {width} x {height} px\n"
                f"Tamanho original: {original_text}\n"
                f"Tamanho otimizado: {optimized_text}\n"
                f"Redução aproximada: {reduction:.1f}%"
            )
        )

    def clear_all(self):
        self.selected_image_path = ""
        self.original_image = None
        self.original_size_bytes = 0
        self.optimized_size_bytes = 0
        self.last_saved_path = ""

        self.file_label.configure(text="Nenhuma imagem selecionada.")
        self.info_label.configure(
            text=(
                "Selecione uma imagem para ver os detalhes.\n\n"
                "Formatos aceitos:\n"
                "• JPG\n"
                "• JPEG\n"
                "• PNG\n"
                "• WEBP"
            )
        )
        self.stats_label.configure(text="Nenhuma compressão realizada ainda.")
        self.filename_entry.delete(0, "end")
        self.filename_entry.insert(0, "imagem_otimizada")
        self.format_option.set("JPG")
        self.quality_option.set("Média - 75%")
        self.quality_option.configure(state="normal")
        self.resize_option.set("Largura máxima 1280 px")

        self.show_status("Campos limpos.", error=False)

    def format_size(self, size_bytes):
        if size_bytes < 1024:
            return f"{size_bytes} B"

        if size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"

        return f"{size_bytes / (1024 * 1024):.2f} MB"

    def show_status(self, message, error=False):
        color = "#FF6B6B" if error else "#7ED957"
        self.status_label.configure(text=message, text_color=color)


def re_sub_filename(text):
    import re

    text = re.sub(r"[^a-z0-9\s_-]", "", text)
    text = re.sub(r"\s+", "_", text)
    text = re.sub(r"_+", "_", text)
    text = text.strip("_")

    return text