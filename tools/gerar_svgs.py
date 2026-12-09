# -*- coding: utf-8 -*-
"""
Gera as imagens SVG do README de perfil da organização Zat Electronic.

Uso (na raiz do repositório .github):
    python tools/gerar_svgs.py

Saída: profile/assets/*.svg
Edite os textos/cores aqui e rode o script de novo — não edite os SVGs à mão.
"""

from pathlib import Path
from xml.sax.saxutils import escape

# --------------------------------------------------------------------------
# Paleta Zat Electronic
# --------------------------------------------------------------------------
FUNDO = "#0D1117"        # fundo escuro (mesmo tom do GitHub dark)
FUNDO_CARD = "#161B22"   # fundo dos cards
BORDA = "#30363D"        # bordas discretas
DESTAQUE = "#00BFFF"     # azul ciano da marca
DESTAQUE_2 = "#0077B6"   # azul escuro para gradiente
TEXTO = "#E6EDF3"        # texto principal
TEXTO_2 = "#8B949E"      # texto secundário

FONTE = "Segoe UI, Helvetica, Arial, sans-serif"
FONTE_MONO = "Consolas, 'Courier New', monospace"

LARGURA = 900  # largura base de todos os SVGs (o README escala para 100%)

SAIDA = Path(__file__).resolve().parent.parent / "profile" / "assets"


# --------------------------------------------------------------------------
# Utilitários
# --------------------------------------------------------------------------
def svg(altura: int, corpo: str) -> str:
    """Envelopa o conteúdo em um SVG com a largura padrão."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{LARGURA}" height="{altura}" '
        f'viewBox="0 0 {LARGURA} {altura}">\n{corpo}\n</svg>\n'
    )


def texto(x, y, conteudo, tam=16, cor=TEXTO, peso="normal", ancora="start",
          fonte=FONTE, espac=0):
    return (
        f'<text x="{x}" y="{y}" font-family="{fonte}" font-size="{tam}" '
        f'font-weight="{peso}" fill="{cor}" text-anchor="{ancora}" '
        f'letter-spacing="{espac}">{escape(conteudo)}</text>'
    )


def trilhas_pcb(altura: int) -> str:
    """Desenha trilhas decorativas estilo PCB nas laterais."""
    linhas = []
    for i, y in enumerate(range(30, altura - 20, 28)):
        x1 = 20 + (i % 3) * 12
        linhas.append(
            f'<path d="M0 {y} H{x1 + 40} L{x1 + 60} {y + 14} H{x1 + 90}" '
            f'stroke="{DESTAQUE}" stroke-opacity="0.18" stroke-width="2" fill="none"/>'
            f'<circle cx="{x1 + 90}" cy="{y + 14}" r="4" fill="none" '
            f'stroke="{DESTAQUE}" stroke-opacity="0.35" stroke-width="2"/>'
        )
        xd = LARGURA - x1
        linhas.append(
            f'<path d="M{LARGURA} {y} H{xd - 40} L{xd - 60} {y + 14} H{xd - 90}" '
            f'stroke="{DESTAQUE}" stroke-opacity="0.18" stroke-width="2" fill="none"/>'
            f'<circle cx="{xd - 90}" cy="{y + 14}" r="4" fill="none" '
            f'stroke="{DESTAQUE}" stroke-opacity="0.35" stroke-width="2"/>'
        )
    return "\n".join(linhas)


# --------------------------------------------------------------------------
# Peças
# --------------------------------------------------------------------------
def header() -> str:
    alt = 230
    corpo = f"""
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{DESTAQUE_2}"/>
    <stop offset="1" stop-color="{DESTAQUE}"/>
  </linearGradient>
</defs>
<rect x="1" y="1" width="{LARGURA - 2}" height="{alt - 2}" rx="14" fill="{FUNDO}" stroke="{BORDA}"/>
{trilhas_pcb(alt)}
{texto(LARGURA / 2, 88, "ZAT ELECTRONIC", 46, TEXTO, "bold", "middle", espac=6)}
<rect x="{LARGURA / 2 - 160}" y="104" width="320" height="4" rx="2" fill="url(#g)"/>
{texto(LARGURA / 2, 142, "Hardware · Firmware · IoT · Automação", 20, DESTAQUE, "600", "middle")}
{texto(LARGURA / 2, 176, "Do esquemático ao firmware — damos vida à placa.", 16, TEXTO_2, "normal", "middle")}
{texto(LARGURA / 2, 208, "OSASCO · SP · BRASIL", 12, TEXTO_2, "normal", "middle", FONTE_MONO, 3)}
"""
    return svg(alt, corpo)


def titulo(numero: str, nome: str) -> str:
    alt = 64
    corpo = f"""
<rect width="{LARGURA}" height="{alt}" fill="none"/>
{texto(4, 40, numero, 22, DESTAQUE, "bold", fonte=FONTE_MONO)}
{texto(50, 40, nome.upper(), 22, TEXTO, "bold", espac=2)}
<rect x="0" y="54" width="{LARGURA}" height="2" fill="{BORDA}"/>
<rect x="0" y="54" width="120" height="2" fill="{DESTAQUE}"/>
"""
    return svg(alt, corpo)


def sobre() -> str:
    linhas = [
        "A Zat Electronic desenvolve soluções completas em eletrônica:",
        "projeto de placas de circuito impresso, firmware embarcado e",
        "integração entre hardware e software — da ideia ao protótipo testado.",
        "",
        "Atuamos com IoT, automação, instrumentação e IA aplicada à engenharia,",
        "e mantemos projetos open source de placas, shields, módulos e firmware.",
    ]
    alt = 60 + len(linhas) * 28
    corpo = [f'<rect x="1" y="1" width="{LARGURA - 2}" height="{alt - 2}" rx="12" fill="{FUNDO_CARD}" stroke="{BORDA}"/>',
             f'<rect x="0" y="0" width="6" height="{alt}" rx="3" fill="{DESTAQUE}"/>']
    for i, l in enumerate(linhas):
        corpo.append(texto(36, 46 + i * 28, l, 17, TEXTO))
    return svg(alt, "\n".join(corpo))


def servicos() -> str:
    cards = [
        ("PCB", "Projeto de PCB", ["Esquemático, layout", "e stackup em KiCad"]),
        ("FW", "Firmware", ["ESP32, STM32, PIC,", "Arduino e RP2040"]),
        ("IoT", "IoT & Automação", ["Wi-Fi, BLE, MQTT,", "OTA e dashboards"]),
        ("LAB", "Protótipo & Testes", ["Montagem, depuração", "e validação em bancada"]),
    ]
    alt = 190
    gap = 16
    w = (LARGURA - gap * (len(cards) - 1)) / len(cards)
    corpo = []
    for i, (sigla, nome, desc) in enumerate(cards):
        x = i * (w + gap)
        corpo.append(f'<rect x="{x + 1}" y="1" width="{w - 2}" height="{alt - 2}" rx="12" fill="{FUNDO_CARD}" stroke="{BORDA}"/>')
        corpo.append(f'<rect x="{x + 20}" y="22" width="56" height="32" rx="6" fill="none" stroke="{DESTAQUE}" stroke-width="2"/>')
        corpo.append(texto(x + 48, 44, sigla, 14, DESTAQUE, "bold", "middle", FONTE_MONO))
        corpo.append(texto(x + 20, 92, nome, 18, TEXTO, "bold"))
        for j, d in enumerate(desc):
            corpo.append(texto(x + 20, 124 + j * 24, d, 14, TEXTO_2))
    return svg(alt, "\n".join(corpo))


def footer() -> str:
    alt = 70
    corpo = f"""
<rect x="1" y="1" width="{LARGURA - 2}" height="{alt - 2}" rx="12" fill="{FUNDO}" stroke="{BORDA}"/>
{texto(LARGURA / 2, 32, "ZAT ELECTRONIC", 16, TEXTO, "bold", "middle", espac=4)}
{texto(LARGURA / 2, 54, "Kenneth Pereira Aguiar Tecnologia · contato@zatelectronic.com.br", 13, TEXTO_2, "normal", "middle")}
"""
    return svg(alt, corpo)


# --------------------------------------------------------------------------
def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    arquivos = {
        "header.svg": header(),
        "titulo-sobre.svg": titulo("01", "Sobre a Zat Electronic"),
        "sobre.svg": sobre(),
        "titulo-servicos.svg": titulo("02", "Serviços"),
        "servicos.svg": servicos(),
        "titulo-projetos.svg": titulo("03", "Projetos open source"),
        "titulo-placas.svg": titulo("04", "Nossas placas"),
        "titulo-tecnologias.svg": titulo("05", "Tecnologias"),
        "titulo-contato.svg": titulo("06", "Contato"),
        "footer.svg": footer(),
    }
    for nome, conteudo in arquivos.items():
        (SAIDA / nome).write_text(conteudo, encoding="utf-8")
        print(f"gerado: profile/assets/{nome}")


if __name__ == "__main__":
    main()
