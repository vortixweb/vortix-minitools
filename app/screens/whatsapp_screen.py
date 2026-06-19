import re
import urllib.parse
import webbrowser
import customtkinter as ctk


class WhatsAppScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        self.generated_link = ""

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        title = ctk.CTkLabel(
            self,
            text="Gerador de Link WhatsApp",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.grid(row=0, column=0, padx=40, pady=(45, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self,
            text="Crie links profissionais com mensagem pronta para atendimento comercial.",
            font=ctk.CTkFont(size=16),
            text_color="#AAB4C3"
        )
        subtitle.grid(row=1, column=0, padx=40, pady=(0, 25), sticky="w")

        main_box = ctk.CTkFrame(self, corner_radius=18)
        main_box.grid(row=2, column=0, padx=40, pady=(0, 35), sticky="nsew")
        main_box.grid_columnconfigure(0, weight=1)
        main_box.grid_columnconfigure(1, weight=1)

        form_box = ctk.CTkFrame(main_box, fg_color="transparent")
        form_box.grid(row=0, column=0, padx=28, pady=28, sticky="nsew")
        form_box.grid_columnconfigure(0, weight=1)

        result_box = ctk.CTkFrame(main_box, corner_radius=16)
        result_box.grid(row=0, column=1, padx=(0, 28), pady=28, sticky="nsew")
        result_box.grid_columnconfigure(0, weight=1)

        phone_label = ctk.CTkLabel(
            form_box,
            text="Número do WhatsApp",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        phone_label.grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.phone_entry = ctk.CTkEntry(
            form_box,
            placeholder_text="Ex: 19999998888",
            height=42
        )
        self.phone_entry.grid(row=1, column=0, sticky="ew", pady=(0, 18))

        message_label = ctk.CTkLabel(
            form_box,
            text="Mensagem inicial",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        message_label.grid(row=2, column=0, sticky="w", pady=(0, 8))

        self.message_textbox = ctk.CTkTextbox(
            form_box,
            height=150,
            corner_radius=12
        )
        self.message_textbox.grid(row=3, column=0, sticky="ew", pady=(0, 18))
        self.message_textbox.insert(
            "1.0",
            "Olá! Vim pelo site e gostaria de mais informações."
        )

        company_label = ctk.CTkLabel(
            form_box,
            text="Nome da empresa ou atendimento",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        company_label.grid(row=4, column=0, sticky="w", pady=(0, 8))

        self.company_entry = ctk.CTkEntry(
            form_box,
            placeholder_text="Ex: VortixWeb",
            height=42
        )
        self.company_entry.grid(row=5, column=0, sticky="ew", pady=(0, 18))

        self.generate_button = ctk.CTkButton(
            form_box,
            text="Gerar link",
            height=44,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.generate_link
        )
        self.generate_button.grid(row=6, column=0, sticky="ew", pady=(6, 10))

        self.clear_button = ctk.CTkButton(
            form_box,
            text="Limpar campos",
            height=40,
            fg_color="#3A3A3A",
            hover_color="#4A4A4A",
            command=self.clear_fields
        )
        self.clear_button.grid(row=7, column=0, sticky="ew")

        result_title = ctk.CTkLabel(
            result_box,
            text="Link gerado",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        result_title.grid(row=0, column=0, padx=24, pady=(24, 10), sticky="w")

        result_info = ctk.CTkLabel(
            result_box,
            text="Depois de gerar, você pode copiar ou abrir o link no navegador.",
            font=ctk.CTkFont(size=14),
            text_color="#AAB4C3",
            justify="left",
            wraplength=350
        )
        result_info.grid(row=1, column=0, padx=24, pady=(0, 18), sticky="w")

        self.result_textbox = ctk.CTkTextbox(
            result_box,
            height=120,
            corner_radius=12
        )
        self.result_textbox.grid(row=2, column=0, padx=24, pady=(0, 18), sticky="ew")
        self.result_textbox.configure(state="disabled")

        self.copy_button = ctk.CTkButton(
            result_box,
            text="Copiar link",
            height=42,
            state="disabled",
            command=self.copy_link
        )
        self.copy_button.grid(row=3, column=0, padx=24, pady=(0, 10), sticky="ew")

        self.open_button = ctk.CTkButton(
            result_box,
            text="Abrir link",
            height=42,
            state="disabled",
            command=self.open_link
        )
        self.open_button.grid(row=4, column=0, padx=24, pady=(0, 18), sticky="ew")

        self.status_label = ctk.CTkLabel(
            result_box,
            text="Preencha os dados e clique em gerar.",
            font=ctk.CTkFont(size=13),
            text_color="#7F8CA3",
            justify="left",
            wraplength=350
        )
        self.status_label.grid(row=5, column=0, padx=24, pady=(0, 24), sticky="w")

        tip_box = ctk.CTkFrame(result_box, corner_radius=12, fg_color="#1E293B")
        tip_box.grid(row=6, column=0, padx=24, pady=(0, 24), sticky="ew")

        tip_text = ctk.CTkLabel(
            tip_box,
            text=(
                "Dica VortixWeb:\n"
                "Use esse link no Instagram, site, catálogo digital, cartão virtual "
                "ou botão de atendimento."
            ),
            font=ctk.CTkFont(size=13),
            text_color="#C8D0DC",
            justify="left",
            wraplength=330
        )
        tip_text.pack(padx=16, pady=14, anchor="w")

    def generate_link(self):
        phone = self.phone_entry.get().strip()
        message = self.message_textbox.get("1.0", "end").strip()
        company = self.company_entry.get().strip()

        clean_phone = self.clean_phone(phone)

        if not clean_phone:
            self.show_status("Digite um número de WhatsApp válido.", error=True)
            return

        if len(clean_phone) < 10:
            self.show_status("O número parece curto demais. Verifique DDD e telefone.", error=True)
            return

        if not clean_phone.startswith("55"):
            clean_phone = "55" + clean_phone

        final_message = message

        if company:
            final_message = f"{message}\n\nAtendimento: {company}"

        encoded_message = urllib.parse.quote(final_message)
        self.generated_link = f"https://wa.me/{clean_phone}?text={encoded_message}"

        self.result_textbox.configure(state="normal")
        self.result_textbox.delete("1.0", "end")
        self.result_textbox.insert("1.0", self.generated_link)
        self.result_textbox.configure(state="disabled")

        self.copy_button.configure(state="normal")
        self.open_button.configure(state="normal")

        self.show_status("Link gerado com sucesso.", error=False)

    def clean_phone(self, phone):
        return re.sub(r"\D", "", phone)

    def copy_link(self):
        if not self.generated_link:
            self.show_status("Gere um link primeiro.", error=True)
            return

        self.clipboard_clear()
        self.clipboard_append(self.generated_link)
        self.show_status("Link copiado para a área de transferência.", error=False)

    def open_link(self):
        if not self.generated_link:
            self.show_status("Gere um link primeiro.", error=True)
            return

        webbrowser.open(self.generated_link)
        self.show_status("Link aberto no navegador.", error=False)

    def clear_fields(self):
        self.phone_entry.delete(0, "end")
        self.company_entry.delete(0, "end")
        self.message_textbox.delete("1.0", "end")
        self.message_textbox.insert(
            "1.0",
            "Olá! Vim pelo site e gostaria de mais informações."
        )

        self.generated_link = ""

        self.result_textbox.configure(state="normal")
        self.result_textbox.delete("1.0", "end")
        self.result_textbox.configure(state="disabled")

        self.copy_button.configure(state="disabled")
        self.open_button.configure(state="disabled")
        self.show_status("Campos limpos. Preencha os dados para gerar um novo link.", error=False)

    def show_status(self, message, error=False):
        color = "#FF6B6B" if error else "#7ED957"
        self.status_label.configure(text=message, text_color=color)