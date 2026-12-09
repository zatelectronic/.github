# -*- coding: utf-8 -*-
"""
Gera as imagens SVG dos READMEs de perfil no GitHub — ZAT ELECTRONIC.
Cores: Paleta Oficial ZAT v1.0 (02/12/2026), tema "ZAT Navy".

Uso:
    python tools/gerar_svgs.py pessoal   -> perfil KENNETHZAT   (saída: assets/)
    python tools/gerar_svgs.py org       -> perfil zatelectronic (saída: profile/assets/)

Edite textos/cores aqui e rode de novo — não edite os SVGs à mão.
O símbolo da marca (assets/simbolo.png) é embutido no header em base64,
porque SVG exibido como <img> no GitHub não carrega imagens externas.
"""

import base64
import sys
from pathlib import Path
from xml.sax.saxutils import escape

# --------------------------------------------------------------------------
# Paleta Oficial ZAT v1.0 — tema ZAT Navy
# --------------------------------------------------------------------------
FUNDO_PROFUNDO = "#021C40"   # Navy 950
FUNDO = "#032B5E"            # ZAT Navy (Navy 900)
SUPERFICIE = "#0B4386"       # Navy 800
CONTORNO = "#1C5FA8"         # Navy 700
DESTAQUE = "#00A2FF"         # ZAT Ciano (Ciano 500)
TEXTO = "#FFFFFF"            # Branco
TEXTO_2 = "#8CCBF2"          # Ciano claro de interface (texto secundário)

# Tipografia oficial: rótulos em Arial Narrow Bold caixa alta, texto em Arial
FONTE = "Arial, 'Liberation Sans', Helvetica, sans-serif"
FONTE_ROTULO = "'Arial Narrow', 'Liberation Sans Narrow', Arial, sans-serif"

LARGURA = 900
RAIZ = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# Conteúdo de cada perfil
# --------------------------------------------------------------------------
PERFIS = {
    "pessoal": {
        "saida": RAIZ / "assets",
        "nome": "KENNETH ZAT",
        "subtitulo": "ENGENHEIRO ELETRÔNICO · HARDWARE & FIRMWARE",
        "frase": "Do esquemático ao firmware — dou vida à placa.",
        "rodape_1": "KENNETH ZAT",
        "rodape_2": "Fundador da ZAT ELECTRONIC · Osasco/SP",
        "sobre": [
            "Engenheiro Eletrônico formado pela UNIP (2017–2021).",
            "Projeto placas de circuito impresso — do esquemático ao layout —",
            "e desenvolvo o firmware que roda nelas.",
            "",
            "Trabalho com ESP32, STM32, PIC, Arduino e RP2040, IoT,",
            "instrumentação e IA aplicada à engenharia.",
        ],
        "cards": [
            ("PCB", "Projeto de PCB", ["Esquemático, layout", "e stackup em KiCad"]),
            ("FW", "Firmware", ["C/C++ para ESP32,", "STM32, PIC e RP2040"]),
            ("IoT", "IoT", ["Wi-Fi, BLE, MQTT,", "OTA e dashboards"]),
            ("APP", "Apps desktop", ["Python + PySide6", "para bancada e testes"]),
        ],
        "titulos": [
            ("titulo-sobre", "01", "Sobre mim"),
            ("titulo-faco", "02", "O que eu faço"),
            ("titulo-zat", "03", "ZAT ELECTRONIC"),
            ("titulo-tecnologias", "04", "Tecnologias"),
            ("titulo-atividade", "05", "Atividade"),
            ("titulo-contato", "06", "Contato"),
        ],
    },
    "org": {
        "saida": RAIZ / "profile" / "assets",
        "nome": "ZAT ELECTRONIC",
        "subtitulo": "HARDWARE · FIRMWARE · IoT · AUTOMAÇÃO",
        "frase": "Do esquemático ao firmware — damos vida à placa.",
        "rodape_1": "ZAT ELECTRONIC",
        "rodape_2": "Kenneth Pereira Aguiar Tecnologia · contato@zatelectronic.com.br",
        "sobre": [
            "A ZAT ELECTRONIC desenvolve soluções completas em eletrônica:",
            "projeto de placas de circuito impresso, firmware embarcado e",
            "integração entre hardware e software — da ideia ao protótipo testado.",
            "",
            "Atuamos com IoT, automação, instrumentação e IA aplicada à engenharia,",
            "e mantemos projetos open source de placas, shields, módulos e firmware.",
        ],
        "cards": [
            ("PCB", "Projeto de PCB", ["Esquemático, layout", "e stackup em KiCad"]),
            ("FW", "Firmware", ["ESP32, STM32, PIC,", "Arduino e RP2040"]),
            ("IoT", "IoT & Automação", ["Wi-Fi, BLE, MQTT,", "OTA e dashboards"]),
            ("LAB", "Protótipo & Testes", ["Montagem, depuração", "e validação em bancada"]),
        ],
        "titulos": [
            ("titulo-sobre", "01", "Sobre a ZAT ELECTRONIC"),
            ("titulo-servicos", "02", "Serviços"),
            ("titulo-projetos", "03", "Projetos open source"),
            ("titulo-placas", "04", "Nossas placas"),
            ("titulo-tecnologias", "05", "Tecnologias"),
            ("titulo-contato", "06", "Contato"),
        ],
    },
}


# --------------------------------------------------------------------------
# Utilitários
# --------------------------------------------------------------------------
def svg(altura: int, corpo: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{LARGURA}" '
        f'height="{altura}" viewBox="0 0 {LARGURA} {altura}">\n{corpo}\n</svg>\n'
    )


def texto(x, y, conteudo, tam=16, cor=TEXTO, peso="normal", ancora="start",
          fonte=FONTE, espac=0):
    return (
        f'<text x="{x}" y="{y}" font-family="{fonte}" font-size="{tam}" '
        f'font-weight="{peso}" fill="{cor}" text-anchor="{ancora}" '
        f'letter-spacing="{espac}">{escape(conteudo)}</text>'
    )


def caixa(x, y, w, h, raio=12, fundo=FUNDO, borda=CONTORNO):
    # recuo de 1 px para a borda não ser cortada na lateral do SVG
    return (f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" '
            f'rx="{raio}" fill="{fundo}" stroke="{borda}" stroke-width="2"/>')


def trilha(x, y, sentido=1, comp=70):
    """Motivo gráfico da marca: trilha a 45° terminando em pad redondo."""
    x2 = x + sentido * comp
    x3 = x2 + sentido * 22
    return (
        f'<path d="M{x} {y} H{x2} L{x3} {y + 22}" stroke="{CONTORNO}" '
        f'stroke-width="3" fill="none" stroke-linecap="round"/>'
        f'<circle cx="{x3 + sentido * 5}" cy="{y + 27}" r="7" fill="{FUNDO_PROFUNDO}" '
        f'stroke="{DESTAQUE}" stroke-width="3"/>'
    )


def simbolo_base64() -> str:
    arq = RAIZ / ("assets" if (RAIZ / "assets" / "simbolo.png").exists() else "profile/assets") / "simbolo.png"
    return base64.b64encode(arq.read_bytes()).decode("ascii")


# --------------------------------------------------------------------------
# Peças
# --------------------------------------------------------------------------
def header(p) -> str:
    alt = 250
    sim_w, sim_h = 110, 120
    corpo = [
        caixa(0, 0, LARGURA, alt, 14, FUNDO_PROFUNDO),
        trilha(1, 40, 1), trilha(1, 110, 1, 40), trilha(1, 180, 1, 90),
        trilha(LARGURA - 1, 40, -1, 90), trilha(LARGURA - 1, 110, -1, 40), trilha(LARGURA - 1, 180, -1),
        f'<image x="{LARGURA / 2 - sim_w / 2}" y="22" width="{sim_w}" height="{sim_h}" '
        f'href="data:image/png;base64,{simbolo_base64()}"/>',
        texto(LARGURA / 2, 180, p["nome"], 40, TEXTO, "bold", "middle", FONTE_ROTULO, 6),
        texto(LARGURA / 2, 208, p["subtitulo"], 16, DESTAQUE, "bold", "middle", FONTE_ROTULO, 2),
        texto(LARGURA / 2, 234, p["frase"], 15, TEXTO_2, "normal", "middle"),
    ]
    return svg(alt, "\n".join(corpo))


def titulo(numero: str, nome: str) -> str:
    alt = 64
    corpo = [
        f'<rect x="0" y="10" width="48" height="36" rx="8" fill="{DESTAQUE}"/>',
        # texto sobre ciano = Navy (regra da paleta: contraste 5,0:1)
        texto(24, 35, numero, 18, FUNDO, "bold", "middle", FONTE_ROTULO),
        texto(62, 37, nome.upper(), 24, FUNDO, "bold", fonte=FONTE_ROTULO, espac=2),
        f'<rect x="0" y="56" width="{LARGURA}" height="3" rx="1.5" fill="{CONTORNO}"/>',
        f'<rect x="0" y="56" width="140" height="3" rx="1.5" fill="{DESTAQUE}"/>',
        f'<circle cx="{LARGURA - 8}" cy="57.5" r="6" fill="{FUNDO}" stroke="{DESTAQUE}" stroke-width="3"/>',
    ]
    return svg(alt, "\n".join(corpo))


def titulo_escuro(numero: str, nome: str) -> str:
    """Versão com texto branco, para o tema escuro do GitHub."""
    return titulo(numero, nome).replace(
        f'fill="{FUNDO}" text-anchor="start"', f'fill="{TEXTO}" text-anchor="start"')


def sobre(p) -> str:
    linhas = p["sobre"]
    alt = 56 + len(linhas) * 28
    corpo = [caixa(0, 0, LARGURA, alt),
             f'<rect x="1" y="1" width="8" height="{alt - 2}" rx="4" fill="{DESTAQUE}"/>']
    for i, l in enumerate(linhas):
        corpo.append(texto(38, 44 + i * 28, l, 17, TEXTO))
    return svg(alt, "\n".join(corpo))


def cards(p) -> str:
    itens = p["cards"]
    alt, gap = 190, 16
    w = (LARGURA - gap * (len(itens) - 1)) / len(itens)
    corpo = []
    for i, (sigla, nome, desc) in enumerate(itens):
        x = i * (w + gap)
        corpo.append(caixa(x, 0, w, alt))
        corpo.append(f'<rect x="{x + 20}" y="22" width="60" height="32" rx="6" fill="{DESTAQUE}"/>')
        corpo.append(texto(x + 50, 44, sigla, 15, FUNDO, "bold", "middle", FONTE_ROTULO, 1))
        corpo.append(texto(x + 20, 92, nome, 18, TEXTO, "bold"))
        for j, d in enumerate(desc):
            corpo.append(texto(x + 20, 124 + j * 24, d, 14, TEXTO_2))
    return svg(alt, "\n".join(corpo))


def footer(p) -> str:
    alt = 76
    corpo = [
        caixa(0, 0, LARGURA, alt, 12, FUNDO_PROFUNDO),
        trilha(1, 14, 1, 50), trilha(LARGURA - 1, 14, -1, 50),
        texto(LARGURA / 2, 34, p["rodape_1"], 18, TEXTO, "bold", "middle", FONTE_ROTULO, 4),
        texto(LARGURA / 2, 58, p["rodape_2"], 13, TEXTO_2, "normal", "middle"),
    ]
    return svg(alt, "\n".join(corpo))


# --------------------------------------------------------------------------
def main() -> None:
    nome = sys.argv[1] if len(sys.argv) > 1 else ""
    if nome not in PERFIS:
        print("Uso: python tools/gerar_svgs.py [pessoal|org]")
        sys.exit(1)
    p = PERFIS[nome]
    saida = p["saida"]
    saida.mkdir(parents=True, exist_ok=True)

    arquivos = {
        "header.svg": header(p),
        "sobre.svg": sobre(p),
        "cards.svg": cards(p),
        "footer.svg": footer(p),
    }
    for arq, num, txt in p["titulos"]:
        arquivos[f"{arq}.svg"] = titulo(num, txt)            # tema claro do GitHub
        arquivos[f"{arq}-escuro.svg"] = titulo_escuro(num, txt)  # tema escuro do GitHub

    for arq, conteudo in arquivos.items():
        (saida / arq).write_text(conteudo, encoding="utf-8")
        print(f"gerado: {(saida / arq).relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
