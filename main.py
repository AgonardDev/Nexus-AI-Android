import flet as ft
import requests
import random

def main(page: ft.Page):
    # --- CONFIGURAÇÃO DA PÁGINA (ESTILO ANDROID) ---
    page.title = "NEXUS GURIZADA BR"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0e1117"  # Fundo preto profundo
    page.padding = 20
    page.window_width = 400   # Simula tamanho de celular no PC
    page.window_height = 700
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Cores Oficiais
    COR_DOURADA = "#D4AF37"
    COR_PRETA = "#0e1117"

    # --- LÓGICA DE NAVEGAÇÃO ---
    def mudar_aba(e):
        index = e.control.selected_index
        container_logos.visible = (index == 0)
        container_raid.visible = (index == 1)
        container_posts.visible = (index == 2)
        page.update()

    # --- MOTOR DE IA (LOGOS) ---
    def gerar_logo(e):
        if not in_logo.value: return
        btn_logo.text = "GERANDO..."; btn_logo.disabled = True
        img_res.visible = False; page.update()
        
        # Tradutor básico para evitar que a IA se perca no português
        tema = in_logo.value.lower().strip()
        traducoes = {"caveira": "skull", "lobo": "wolf", "faca": "knife", "soldado": "soldier"}
        tema_en = traducoes.get(tema, tema)
        
        seed = random.randint(1, 99999)
        # Link blindado para estilo Rust
        url = f"https://image.pollinations.ai/prompt/gaming_logo_{tema_en}_rust_game_style?nologo=true&seed={seed}"
        
        img_res.src = url
        img_res.visible = True
        btn_logo.text = "GERAR IDENTIDADE"
        btn_logo.disabled = False
        page.update()

    # --- UI: ABA LOGOS ---
    in_logo = ft.TextField(label="O que desenhar?", border_color=COR_DOURADA, color=COR_DOURADA)
    btn_logo = ft.ElevatedButton("GERAR IDENTIDADE", bgcolor=COR_DOURADA, color=COR_PRETA, on_click=gerar_logo, width=300)
    img_res = ft.Image(src="", width=300, height=300, border_radius=15, visible=False)
    
    container_logos = ft.Column([
        ft.Text("NEXUS ART", size=30, weight="bold", color=COR_DOURADA),
        in_logo, btn_logo, img_res
    ], horizontal_alignment="center", visible=True)

    # --- UI: ABA RAID ---
    container_raid = ft.Column([
        ft.Text("CÁLCULO DE RAID", size=30, weight="bold", color=COR_DOURADA),
        ft.Container(
            content=ft.Text("🚪 Porta Chapa: 1 C4\n📦 Porta Garagem: 2 C4\n🧱 Parede Pedra: 2 C4\n⚙️ Parede Metal: 4 C4", size=20),
            padding=20, border=ft.border.all(1, COR_DOURADA), border_radius=10
        )
    ], horizontal_alignment="center", visible=False)

    # --- UI: ABA POSTS ---
    def criar_post(e):
        txt_post.value = f"🔥 [GURIZADA BR] 🔥\nBora pro wipe! Foco no objetivo: {in_post.value.upper()}\n\nSem choro, só raid! 🚀"
        page.update()

    in_post = ft.TextField(label="Tema do Post", border_color=COR_DOURADA)
    txt_post = ft.Text("", size=16, italic=True)
    container_posts = ft.Column([
        ft.Text("MARKETING IA", size=30, weight="bold", color=COR_DOURADA),
        in_post,
        ft.ElevatedButton("GERAR TEXTO", on_click=criar_post, bgcolor=COR_DOURADA, color=COR_PRETA),
        txt_post
    ], horizontal_alignment="center", visible=False)

    # --- BARRA DE NAVEGAÇÃO ANDROID ---
    page.navigation_bar = ft.NavigationBar(
        bgcolor="#1a1c23",
        selected_index=0,
        on_change=mudar_aba,
        destinations=[
            ft.NavigationDestination(icon=ft.icons.PALETTE, label="Logos"),
            ft.NavigationDestination(icon=ft.icons.EXPLOSIVE, label="Raid"),
            ft.NavigationDestination(icon=ft.icons.CHAT, label="Posts"),
        ]
    )

    page.add(container_logos, container_raid, container_posts)

if __name__ == "__main__":
    ft.app(target=main)