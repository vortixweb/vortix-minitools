import re
from datetime import datetime
from tkinter import filedialog

import customtkinter as ctk
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt


class TextScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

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
            text="Formatador ABNT",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.grid(row=0, column=0, padx=40, pady=(35, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self.scroll,
            text="Organize textos e gere documentos Word com formatação acadêmica padrão ABNT.",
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

        self.create_form(form_box)
        self.create_preview(preview_box)

    def create_form(self, master):
        title_label = ctk.CTkLabel(
            master,
            text="Dados do documento",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.grid(row=0, column=0, sticky="w", pady=(0, 18))

        self.work_title_entry = self.create_entry(
            master,
            row=1,
            label="Título do trabalho",
            placeholder="Ex: A importância da presença digital para pequenas empresas"
        )

        self.author_entry = self.create_entry(
            master,
            row=3,
            label="Nome do autor",
            placeholder="Ex: Rogério Lima"
        )

        self.institution_entry = self.create_entry(
            master,
            row=5,
            label="Instituição",
            placeholder="Ex: Nome da escola, faculdade ou empresa"
        )

        self.city_entry = self.create_entry(
            master,
            row=7,
            label="Cidade",
            placeholder="Ex: Campinas"
        )

        current_year = str(datetime.now().year)

        self.year_entry = self.create_entry(
            master,
            row=9,
            label="Ano",
            placeholder=current_year
        )
        self.year_entry.insert(0, current_year)

        text_label = ctk.CTkLabel(
            master,
            text="Texto do trabalho",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        text_label.grid(row=11, column=0, sticky="w", pady=(10, 8))

        self.input_textbox = ctk.CTkTextbox(
            master,
            height=220,
            corner_radius=12
        )
        self.input_textbox.grid(row=12, column=0, sticky="ew", pady=(0, 14))
        self.input_textbox.insert(
            "1.0",
            "Cole aqui o texto do trabalho.\n\n"
            "Use uma linha em branco para separar os parágrafos."
        )

        references_label = ctk.CTkLabel(
            master,
            text="Referências",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        references_label.grid(row=13, column=0, sticky="w", pady=(0, 8))

        self.references_textbox = ctk.CTkTextbox(
            master,
            height=110,
            corner_radius=12
        )
        self.references_textbox.grid(row=14, column=0, sticky="ew", pady=(0, 16))
        self.references_textbox.insert(
            "1.0",
            "Cole aqui as referências, uma por linha."
        )

        buttons_box = ctk.CTkFrame(master, fg_color="transparent")
        buttons_box.grid(row=15, column=0, sticky="ew", pady=(0, 10))
        buttons_box.grid_columnconfigure((0, 1), weight=1)

        organize_button = ctk.CTkButton(
            buttons_box,
            text="Organizar texto",
            height=42,
            command=self.organize_text
        )
        organize_button.grid(row=0, column=0, padx=(0, 8), sticky="ew")

        generate_button = ctk.CTkButton(
            buttons_box,
            text="Gerar Word ABNT",
            height=42,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.generate_docx
        )
        generate_button.grid(row=0, column=1, padx=(8, 0), sticky="ew")

        clear_button = ctk.CTkButton(
            master,
            text="Limpar tudo",
            height=40,
            fg_color="#3A3A3A",
            hover_color="#4A4A4A",
            command=self.clear_all
        )
        clear_button.grid(row=16, column=0, sticky="ew")

    def create_preview(self, master):
        title = ctk.CTkLabel(
            master,
            text="O que será aplicado",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.grid(row=0, column=0, padx=24, pady=(24, 12), sticky="w")

        info = ctk.CTkLabel(
            master,
            text=(
                "O documento Word será gerado com uma formatação acadêmica básica:\n\n"
                "• Papel A4\n"
                "• Margens: superior/esquerda 3 cm\n"
                "• Margens: inferior/direita 2 cm\n"
                "• Fonte Arial 12\n"
                "• Espaçamento 1,5\n"
                "• Texto justificado\n"
                "• Recuo de primeira linha\n"
                "• Capa simples\n"
                "• Página de referências\n"
                "• Nome do arquivo baseado no título"
            ),
            font=ctk.CTkFont(size=14),
            text_color="#C8D0DC",
            justify="left",
            wraplength=360
        )
        info.grid(row=1, column=0, padx=24, pady=(0, 18), sticky="w")

        warning_box = ctk.CTkFrame(master, corner_radius=12, fg_color="#1E293B")
        warning_box.grid(row=2, column=0, padx=24, pady=(0, 18), sticky="ew")

        warning = ctk.CTkLabel(
            warning_box,
            text=(
                "Observação:\n"
                "ABNT pode variar conforme instituição e tipo de trabalho. "
                "Esta ferramenta gera uma base organizada para editar e finalizar no Word."
            ),
            font=ctk.CTkFont(size=13),
            text_color="#C8D0DC",
            justify="left",
            wraplength=330
        )
        warning.pack(padx=16, pady=14, anchor="w")

        self.counter_label = ctk.CTkLabel(
            master,
            text="Caracteres: 0 | Palavras: 0 | Parágrafos: 0",
            font=ctk.CTkFont(size=13),
            text_color="#AAB4C3",
            justify="left"
        )
        self.counter_label.grid(row=3, column=0, padx=24, pady=(0, 12), sticky="w")

        self.status_label = ctk.CTkLabel(
            master,
            text="Preencha os dados e gere o documento.",
            font=ctk.CTkFont(size=13),
            text_color="#7F8CA3",
            justify="left",
            wraplength=350
        )
        self.status_label.grid(row=4, column=0, padx=24, pady=(0, 24), sticky="w")

        self.input_textbox.bind("<KeyRelease>", self.update_counter_event)
        self.update_counter()

    def create_entry(self, master, row, label, placeholder):
        label_widget = ctk.CTkLabel(
            master,
            text=label,
            font=ctk.CTkFont(size=15, weight="bold")
        )
        label_widget.grid(row=row, column=0, sticky="w", pady=(0, 8))

        entry = ctk.CTkEntry(
            master,
            placeholder_text=placeholder,
            height=40
        )
        entry.grid(row=row + 1, column=0, sticky="ew", pady=(0, 14))

        return entry

    def get_text(self):
        return self.input_textbox.get("1.0", "end").strip()

    def get_references(self):
        return self.references_textbox.get("1.0", "end").strip()

    def organize_plain_text(self, text):
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)

        lines = [line.strip() for line in text.splitlines()]
        text = "\n".join(lines)

        return text.strip()

    def organize_text(self):
        text = self.get_text()

        if not text:
            self.show_status("Cole ou digite o texto do trabalho primeiro.", error=True)
            return

        organized = self.organize_plain_text(text)

        self.input_textbox.delete("1.0", "end")
        self.input_textbox.insert("1.0", organized)

        self.update_counter()
        self.show_status("Texto organizado com sucesso.", error=False)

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

        text = re.sub(r"[^a-z0-9\s_-]", "", text)
        text = re.sub(r"\s+", "_", text)
        text = re.sub(r"_+", "_", text)
        text = text.strip("_")

        if not text:
            text = "trabalho_abnt"

        return f"{text}.docx"

    def generate_docx(self):
        title = self.work_title_entry.get().strip()
        author = self.author_entry.get().strip()
        institution = self.institution_entry.get().strip()
        city = self.city_entry.get().strip()
        year = self.year_entry.get().strip()
        text = self.organize_plain_text(self.get_text())
        references = self.organize_plain_text(self.get_references())

        if not title:
            self.show_status("Digite o título do trabalho.", error=True)
            return

        if not author:
            self.show_status("Digite o nome do autor.", error=True)
            return

        if not text:
            self.show_status("Cole ou digite o texto do trabalho.", error=True)
            return

        suggested_filename = self.create_safe_filename(title)

        file_path = filedialog.asksaveasfilename(
            title="Salvar documento ABNT",
            defaultextension=".docx",
            filetypes=[("Documento Word", "*.docx")],
            initialfile=suggested_filename
        )

        if not file_path:
            return

        try:
            document = Document()

            self.setup_document(document)
            self.create_cover(document, title, author, institution, city, year)
            self.create_body(document, title, text)
            self.create_references(document, references)

            document.save(file_path)

            self.show_status(
                f"Documento gerado com sucesso: {suggested_filename}",
                error=False
            )

        except Exception as error:
            self.show_status(f"Erro ao gerar documento: {error}", error=True)

    def setup_document(self, document):
        section = document.sections[0]
        section.page_width = Cm(21)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(3)
        section.left_margin = Cm(3)
        section.bottom_margin = Cm(2)
        section.right_margin = Cm(2)

        normal_style = document.styles["Normal"]
        normal_style.font.name = "Arial"
        normal_style.font.size = Pt(12)

        paragraph_format = normal_style.paragraph_format
        paragraph_format.line_spacing = 1.5
        paragraph_format.space_after = Pt(0)

    def create_cover(self, document, title, author, institution, city, year):
        if institution:
            p = document.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(institution.upper())
            run.bold = True
            run.font.name = "Arial"
            run.font.size = Pt(12)

        for _ in range(5):
            document.add_paragraph()

        p = document.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(author.upper())
        run.font.name = "Arial"
        run.font.size = Pt(12)

        for _ in range(6):
            document.add_paragraph()

        p = document.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title.upper())
        run.bold = True
        run.font.name = "Arial"
        run.font.size = Pt(12)

        for _ in range(10):
            document.add_paragraph()

        if city:
            p = document.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(city.upper())
            run.font.name = "Arial"
            run.font.size = Pt(12)

        if year:
            p = document.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(year)
            run.font.name = "Arial"
            run.font.size = Pt(12)

        document.add_section(WD_SECTION.NEW_PAGE)

    def create_body(self, document, title, text):
        p = document.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title.upper())
        run.bold = True
        run.font.name = "Arial"
        run.font.size = Pt(12)

        document.add_paragraph()

        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

        for paragraph_text in paragraphs:
            paragraph = document.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            paragraph.paragraph_format.first_line_indent = Cm(1.25)
            paragraph.paragraph_format.line_spacing = 1.5
            paragraph.paragraph_format.space_after = Pt(0)

            run = paragraph.add_run(paragraph_text)
            run.font.name = "Arial"
            run.font.size = Pt(12)

    def create_references(self, document, references):
        if not references:
            return

        document.add_section(WD_SECTION.NEW_PAGE)

        title = document.add_paragraph()
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = title.add_run("REFERÊNCIAS")
        run.bold = True
        run.font.name = "Arial"
        run.font.size = Pt(12)

        document.add_paragraph()

        reference_lines = [
            line.strip()
            for line in references.splitlines()
            if line.strip()
        ]

        for ref in reference_lines:
            paragraph = document.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            paragraph.paragraph_format.line_spacing = 1.0
            paragraph.paragraph_format.space_after = Pt(12)

            run = paragraph.add_run(ref)
            run.font.name = "Arial"
            run.font.size = Pt(12)

    def clear_all(self):
        self.work_title_entry.delete(0, "end")
        self.author_entry.delete(0, "end")
        self.institution_entry.delete(0, "end")
        self.city_entry.delete(0, "end")
        self.year_entry.delete(0, "end")
        self.year_entry.insert(0, str(datetime.now().year))

        self.input_textbox.delete("1.0", "end")
        self.references_textbox.delete("1.0", "end")

        self.update_counter()
        self.show_status("Campos limpos.", error=False)

    def update_counter_event(self, event=None):
        self.update_counter()

    def update_counter(self):
        text = self.get_text()

        characters = len(text)
        words = len(re.findall(r"\b\w+\b", text, flags=re.UNICODE))
        paragraphs = len([p for p in text.split("\n\n") if p.strip()])

        self.counter_label.configure(
            text=f"Caracteres: {characters} | Palavras: {words} | Parágrafos: {paragraphs}"
        )

    def show_status(self, message, error=False):
        color = "#FF6B6B" if error else "#7ED957"
        self.status_label.configure(text=message, text_color=color)