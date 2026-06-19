import re
import socket
import threading
import time
import webbrowser
from urllib.parse import urlparse

import customtkinter as ctk
import requests
from tkinterweb import HtmlFrame


class SiteScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        self.current_url = ""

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
            text="Verificador de Site",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.grid(row=0, column=0, padx=40, pady=(35, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self.scroll,
            text="Confira se um site está online, usa HTTPS, responde rapidamente e visualize a página inicial.",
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

        preview_box = ctk.CTkFrame(self.scroll, corner_radius=18)
        preview_box.grid(row=3, column=0, padx=40, pady=(0, 35), sticky="nsew")
        preview_box.grid_columnconfigure(0, weight=1)
        preview_box.grid_rowconfigure(2, weight=1)

        self.create_form(form_box)
        self.create_result(result_box)
        self.create_preview(preview_box)

    def create_form(self, master):
        section_title = ctk.CTkLabel(
            master,
            text="Analisar site",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        section_title.grid(row=0, column=0, sticky="w", pady=(0, 18))

        url_label = ctk.CTkLabel(
            master,
            text="Endereço do site",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        url_label.grid(row=1, column=0, sticky="w", pady=(0, 8))

        self.url_entry = ctk.CTkEntry(
            master,
            placeholder_text="Ex: vortixweb.com.br",
            height=42
        )
        self.url_entry.grid(row=2, column=0, sticky="ew", pady=(0, 14))
        self.url_entry.insert(0, "vortixweb.com.br")

        analyze_button = ctk.CTkButton(
            master,
            text="Verificar site",
            height=44,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.start_analysis
        )
        analyze_button.grid(row=3, column=0, sticky="ew", pady=(4, 10))

        buttons_box = ctk.CTkFrame(master, fg_color="transparent")
        buttons_box.grid(row=4, column=0, sticky="ew", pady=(0, 20))
        buttons_box.grid_columnconfigure((0, 1), weight=1)

        preview_button = ctk.CTkButton(
            buttons_box,
            text="Carregar prévia",
            height=40,
            command=self.load_preview_from_entry
        )
        preview_button.grid(row=0, column=0, padx=(0, 8), sticky="ew")

        self.open_browser_button = ctk.CTkButton(
            buttons_box,
            text="Abrir no navegador",
            height=40,
            fg_color="#3A3A3A",
            hover_color="#4A4A4A",
            command=self.open_in_browser
        )
        self.open_browser_button.grid(row=0, column=1, padx=(8, 0), sticky="ew")

        clear_button = ctk.CTkButton(
            master,
            text="Limpar",
            height=40,
            fg_color="#3A3A3A",
            hover_color="#4A4A4A",
            command=self.clear_all
        )
        clear_button.grid(row=5, column=0, sticky="ew", pady=(0, 20))

        examples_box = ctk.CTkFrame(master, corner_radius=12, fg_color="#1E293B")
        examples_box.grid(row=6, column=0, sticky="ew", pady=(0, 18))

        examples_text = ctk.CTkLabel(
            examples_box,
            text=(
                "Exemplos aceitos:\n"
                "• vortixweb.com.br\n"
                "• https://vortixweb.com.br\n"
                "• www.site.com.br\n\n"
                "O verificador tenta analisar primeiro com HTTPS."
            ),
            font=ctk.CTkFont(size=13),
            text_color="#C8D0DC",
            justify="left",
            wraplength=420
        )
        examples_text.pack(padx=16, pady=14, anchor="w")

        tip_box = ctk.CTkFrame(master, corner_radius=12, fg_color="#1E293B")
        tip_box.grid(row=7, column=0, sticky="ew")

        tip_text = ctk.CTkLabel(
            tip_box,
            text=(
                "Dica VortixWeb:\n"
                "Um site lento, sem HTTPS ou com informações incompletas pode passar menos confiança "
                "para clientes e visitantes."
            ),
            font=ctk.CTkFont(size=13),
            text_color="#C8D0DC",
            justify="left",
            wraplength=420
        )
        tip_text.pack(padx=16, pady=14, anchor="w")

    def create_result(self, master):
        title = ctk.CTkLabel(
            master,
            text="Resultado da análise",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.grid(row=0, column=0, padx=24, pady=(24, 12), sticky="w")

        self.status_card = ctk.CTkFrame(master, corner_radius=12, fg_color="#1E293B")
        self.status_card.grid(row=1, column=0, padx=24, pady=(0, 18), sticky="ew")
        self.status_card.grid_columnconfigure(0, weight=1)

        self.status_label = ctk.CTkLabel(
            self.status_card,
            text="Aguardando verificação.",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#AAB4C3",
            justify="left",
            wraplength=330
        )
        self.status_label.grid(row=0, column=0, padx=16, pady=14, sticky="w")

        self.result_textbox = ctk.CTkTextbox(
            master,
            height=340,
            corner_radius=12
        )
        self.result_textbox.grid(row=2, column=0, padx=24, pady=(0, 18), sticky="ew")
        self.result_textbox.insert(
            "1.0",
            "Digite um site e clique em verificar."
        )
        self.result_textbox.configure(state="disabled")

        self.copy_button = ctk.CTkButton(
            master,
            text="Copiar resultado",
            height=42,
            state="disabled",
            command=self.copy_result
        )
        self.copy_button.grid(row=3, column=0, padx=24, pady=(0, 24), sticky="ew")

    def create_preview(self, master):
        title = ctk.CTkLabel(
            master,
            text="Prévia da página inicial",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.grid(row=0, column=0, padx=28, pady=(24, 8), sticky="w")

        info = ctk.CTkLabel(
            master,
            text=(
                "A prévia interna mostra uma renderização básica do site. "
                "Sites muito modernos podem aparecer incompletos; nesse caso, use o botão Abrir no navegador."
            ),
            font=ctk.CTkFont(size=13),
            text_color="#AAB4C3",
            justify="left",
            wraplength=900
        )
        info.grid(row=1, column=0, padx=28, pady=(0, 14), sticky="w")

        preview_container = ctk.CTkFrame(master, corner_radius=14)
        preview_container.grid(row=2, column=0, padx=28, pady=(0, 28), sticky="nsew")
        preview_container.grid_columnconfigure(0, weight=1)
        preview_container.grid_rowconfigure(0, weight=1)

        self.html_frame = HtmlFrame(
            preview_container,
            messages_enabled=False,
            vertical_scrollbar=True,
            horizontal_scrollbar=True
        )
        self.html_frame.grid(row=0, column=0, sticky="nsew", padx=12, pady=12)

        self.html_frame.load_html(
            """
            <html>
                <body style="font-family: Arial; padding: 30px;">
                    <h2>Prévia do site</h2>
                    <p>Digite um endereço e clique em <strong>Carregar prévia</strong>.</p>
                </body>
            </html>
            """
        )

    def start_analysis(self):
        raw_url = self.url_entry.get().strip()

        if not raw_url:
            self.show_status("Digite o endereço de um site.", error=True)
            return

        self.copy_button.configure(state="disabled")
        self.show_status("Verificando site, aguarde...", loading=True)
        self.set_result("Analisando...")

        thread = threading.Thread(
            target=self.analyze_site_thread,
            args=(raw_url,),
            daemon=True
        )
        thread.start()

    def analyze_site_thread(self, raw_url):
        try:
            result = self.analyze_site(raw_url)

            self.after(0, lambda: self.set_result(result["text"]))
            self.after(0, lambda: self.show_status(result["status"], error=not result["success"]))
            self.after(0, lambda: self.copy_button.configure(state="normal"))

            if result.get("final_url"):
                self.current_url = result["final_url"]

        except Exception as error:
            message = f"Erro ao verificar site: {error}"
            self.after(0, lambda: self.set_result(message))
            self.after(0, lambda: self.show_status("Erro ao verificar site.", error=True))

    def analyze_site(self, raw_url):
        normalized_url = self.normalize_url(raw_url)
        parsed = urlparse(normalized_url)
        domain = parsed.netloc

        ip_address = self.get_ip_address(domain)

        start_time = time.time()

        response = requests.get(
            normalized_url,
            timeout=10,
            allow_redirects=True,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/120.0 Safari/537.36"
                )
            }
        )

        elapsed = time.time() - start_time
        elapsed_ms = elapsed * 1000

        final_url = response.url
        self.current_url = final_url

        final_parsed = urlparse(final_url)

        uses_https = final_parsed.scheme == "https"
        status_code = response.status_code
        content_type = response.headers.get("Content-Type", "Não informado")
        server = response.headers.get("Server", "Não informado")
        content_size = len(response.content)

        html = response.text if "text/html" in content_type.lower() else ""

        page_title = self.extract_title(html)
        description = self.extract_description(html)

        score = self.calculate_score(
            status_code=status_code,
            uses_https=uses_https,
            elapsed_ms=elapsed_ms,
            page_title=page_title,
            description=description
        )

        text = self.build_result_text(
            original_url=raw_url,
            final_url=final_url,
            domain=domain,
            ip_address=ip_address,
            status_code=status_code,
            uses_https=uses_https,
            elapsed_ms=elapsed_ms,
            content_type=content_type,
            server=server,
            content_size=content_size,
            page_title=page_title,
            description=description,
            score=score
        )

        success = 200 <= status_code < 400

        if success:
            status = f"Site online. Nota básica: {score}/100"
        else:
            status = f"Site respondeu com status {status_code}. Nota básica: {score}/100"

        return {
            "success": success,
            "status": status,
            "text": text,
            "final_url": final_url
        }

    def normalize_url(self, raw_url):
        raw_url = raw_url.strip()

        if not raw_url.startswith(("http://", "https://")):
            return "https://" + raw_url

        return raw_url

    def load_preview_from_entry(self):
        raw_url = self.url_entry.get().strip()

        if not raw_url:
            self.show_status("Digite o endereço de um site para carregar a prévia.", error=True)
            return

        url = self.current_url if self.current_url else self.normalize_url(raw_url)

        self.current_url = url
        self.load_preview(url)

    def load_preview(self, url):
        try:
            self.html_frame.load_html(
                """
                <html>
                    <body style="font-family: Arial; padding: 30px;">
                        <h2>Carregando prévia...</h2>
                        <p>Aguarde enquanto a página é carregada.</p>
                    </body>
                </html>
                """
            )

            self.html_frame.load_website(url)
            self.show_status("Prévia carregada.", error=False)

        except Exception as error:
            self.html_frame.load_html(
                f"""
                <html>
                    <body style="font-family: Arial; padding: 30px;">
                        <h2>Não foi possível carregar a prévia.</h2>
                        <p>{error}</p>
                        <p>Use o botão <strong>Abrir no navegador</strong>.</p>
                    </body>
                </html>
                """
            )
            self.show_status("Não foi possível carregar a prévia interna.", error=True)

    def open_in_browser(self):
        raw_url = self.url_entry.get().strip()

        if not raw_url and not self.current_url:
            self.show_status("Digite o endereço de um site primeiro.", error=True)
            return

        url = self.current_url if self.current_url else self.normalize_url(raw_url)
        webbrowser.open(url)
        self.show_status("Site aberto no navegador.", error=False)

    def get_ip_address(self, domain):
        try:
            clean_domain = domain.split(":")[0]
            return socket.gethostbyname(clean_domain)
        except Exception:
            return "Não encontrado"

    def extract_title(self, html):
        if not html:
            return "Não encontrado"

        match = re.search(
            r"<title[^>]*>(.*?)</title>",
            html,
            re.IGNORECASE | re.DOTALL
        )

        if not match:
            return "Não encontrado"

        title = self.clean_html_text(match.group(1))
        return title if title else "Não encontrado"

    def extract_description(self, html):
        if not html:
            return "Não encontrada"

        patterns = [
            r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']',
            r'<meta\s+content=["\'](.*?)["\']\s+name=["\']description["\']',
            r'<meta\s+property=["\']og:description["\']\s+content=["\'](.*?)["\']',
            r'<meta\s+content=["\'](.*?)["\']\s+property=["\']og:description["\']'
        ]

        for pattern in patterns:
            match = re.search(pattern, html, re.IGNORECASE | re.DOTALL)

            if match:
                description = self.clean_html_text(match.group(1))
                if description:
                    return description

        return "Não encontrada"

    def clean_html_text(self, text):
        text = re.sub(r"\s+", " ", text)
        text = text.replace("&amp;", "&")
        text = text.replace("&quot;", '"')
        text = text.replace("&#039;", "'")
        text = text.replace("&apos;", "'")
        text = text.replace("&lt;", "<")
        text = text.replace("&gt;", ">")
        return text.strip()

    def calculate_score(self, status_code, uses_https, elapsed_ms, page_title, description):
        score = 0

        if 200 <= status_code < 400:
            score += 35

        if uses_https:
            score += 25

        if elapsed_ms <= 1000:
            score += 20
        elif elapsed_ms <= 2500:
            score += 12
        elif elapsed_ms <= 5000:
            score += 6

        if page_title and page_title != "Não encontrado":
            score += 10

        if description and description != "Não encontrada":
            score += 10

        return min(score, 100)

    def build_result_text(
        self,
        original_url,
        final_url,
        domain,
        ip_address,
        status_code,
        uses_https,
        elapsed_ms,
        content_type,
        server,
        content_size,
        page_title,
        description,
        score
    ):
        https_text = "Sim" if uses_https else "Não"
        size_text = self.format_size(content_size)
        speed_text = self.classify_speed(elapsed_ms)

        recommendations = self.build_recommendations(
            status_code=status_code,
            uses_https=uses_https,
            elapsed_ms=elapsed_ms,
            page_title=page_title,
            description=description
        )

        return (
            "RELATÓRIO BÁSICO DO SITE\n"
            "=========================\n\n"
            f"Site informado: {original_url}\n"
            f"URL final: {final_url}\n"
            f"Domínio: {domain}\n"
            f"IP: {ip_address}\n\n"
            "STATUS\n"
            "------\n"
            f"HTTP Status: {status_code}\n"
            f"Site online: {'Sim' if 200 <= status_code < 400 else 'Não/Com alerta'}\n"
            f"Usa HTTPS: {https_text}\n"
            f"Tempo de resposta: {elapsed_ms:.0f} ms ({speed_text})\n"
            f"Nota básica: {score}/100\n\n"
            "PÁGINA\n"
            "------\n"
            f"Título: {page_title}\n"
            f"Descrição: {description}\n"
            f"Tipo de conteúdo: {content_type}\n"
            f"Tamanho da resposta: {size_text}\n"
            f"Servidor: {server}\n\n"
            "RECOMENDAÇÕES\n"
            "-------------\n"
            f"{recommendations}\n\n"
            "Análise gerada pelo Vortix MiniTools."
        )

    def build_recommendations(self, status_code, uses_https, elapsed_ms, page_title, description):
        recommendations = []

        if not (200 <= status_code < 400):
            recommendations.append("- Verificar se o site está respondendo corretamente.")

        if not uses_https:
            recommendations.append("- Ativar HTTPS para passar mais segurança e confiança.")

        if elapsed_ms > 2500:
            recommendations.append("- Melhorar velocidade de carregamento do site.")

        if page_title == "Não encontrado":
            recommendations.append("- Adicionar um título claro para a página.")

        if description == "Não encontrada":
            recommendations.append("- Adicionar uma meta descrição para melhorar apresentação em buscadores.")

        if not recommendations:
            recommendations.append("- Nenhum alerta básico encontrado nesta análise.")

        recommendations.append("- Para uma análise mais completa, verifique também responsividade, SEO e desempenho visual.")

        return "\n".join(recommendations)

    def classify_speed(self, elapsed_ms):
        if elapsed_ms <= 1000:
            return "rápido"

        if elapsed_ms <= 2500:
            return "bom"

        if elapsed_ms <= 5000:
            return "lento"

        return "muito lento"

    def format_size(self, size_bytes):
        if size_bytes < 1024:
            return f"{size_bytes} B"

        if size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"

        return f"{size_bytes / (1024 * 1024):.2f} MB"

    def set_result(self, text):
        self.result_textbox.configure(state="normal")
        self.result_textbox.delete("1.0", "end")
        self.result_textbox.insert("1.0", text)
        self.result_textbox.configure(state="disabled")

    def copy_result(self):
        result = self.result_textbox.get("1.0", "end").strip()

        if not result:
            self.show_status("Não existe resultado para copiar.", error=True)
            return

        self.clipboard_clear()
        self.clipboard_append(result)
        self.show_status("Resultado copiado para a área de transferência.", error=False)

    def clear_all(self):
        self.current_url = ""

        self.url_entry.delete(0, "end")
        self.url_entry.insert(0, "vortixweb.com.br")

        self.set_result("Digite um site e clique em verificar.")

        self.html_frame.load_html(
            """
            <html>
                <body style="font-family: Arial; padding: 30px;">
                    <h2>Prévia do site</h2>
                    <p>Digite um endereço e clique em <strong>Carregar prévia</strong>.</p>
                </body>
            </html>
            """
        )

        self.copy_button.configure(state="disabled")
        self.show_status("Aguardando verificação.", error=False)

    def show_status(self, message, error=False, loading=False):
        if loading:
            color = "#AAB4C3"
        else:
            color = "#FF6B6B" if error else "#7ED957"

        self.status_label.configure(text=message, text_color=color)