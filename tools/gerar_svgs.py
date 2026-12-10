#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gerar_svgs.py — gera as imagens SVG animadas dos READMEs de perfil da ZAT ELECTRONIC.
Paleta Oficial ZAT v1.0 (02/12/2026) — tema "ZAT Navy".

Uso (na raiz do repositório):
    python tools/gerar_svgs.py pessoal   -> KENNETHZAT/kennethzat      (saída: assets/)
    python tools/gerar_svgs.py org       -> zatelectronic/.github      (saída: profile/assets/)

Logos oficiais em  logos/  (embutidos em base64 nos SVGs, porque SVG exibido
como <img> no GitHub não carrega imagens externas):
    logos/logo-branca.png     logo completa branco + ciano (fundo escuro)
    logos/simbolo-branco.png  símbolo "Z" branco + ciano  (fundo escuro)

Fonte única: textos, cores e posições ficam aqui. Não editar os SVGs à mão.
As animações usam SMIL (<animate>, <animateMotion>), que o GitHub exibe.
"""
import base64
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

RAIZ = Path(__file__).resolve().parent.parent
LOGOS = RAIZ / "logos"

# ------------------------------------------------------- Paleta Oficial ZAT v1.0
N950 = "#021C40"   # fundo profundo
N900 = "#032B5E"   # ZAT Navy (fundo)
N800 = "#0B4386"   # superfície
N700 = "#1C5FA8"   # contorno
N600 = "#3470BC"
CIANO = "#00A2FF"  # ZAT Ciano (destaque)
CIANO_CL = "#8CCBF2"  # texto secundário
BRANCO = "#FFFFFF"
OK = "#22C55E"
AVISO = "#FFB020"

# Tipografia oficial: rótulos Arial Narrow Bold caixa alta; texto corrido Arial
ROTULO = "'Arial Narrow','Liberation Sans Narrow','Roboto Condensed',Arial,sans-serif"
TEXTO = "Arial,'Liberation Sans',Helvetica,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'DejaVu Sans Mono',monospace"

L = 900  # largura base de todos os SVGs

# ------------------------------------------------------------------- conteúdo
PERFIS = {
    "pessoal": {
        "saida": RAIZ / "assets",
        "header_titulo": "KENNETH ZAT",
        "header_sub": "ENGENHEIRO ELETRÔNICO",
        "header_dest": "HARDWARE · FIRMWARE · IoT",
        "header_info": "FUNDADOR DA ZAT ELECTRONIC · OSASCO/SP · BRASIL",
        "header_rod_esq": "UNIP · ENG. ELETRÔNICA",
        "header_rod_dir": "GITHUB.COM/KENNETHZAT",
        "header_logo": False,
        "sobre_monograma": "KZ",
        "sobre_nome": "KENNETH PEREIRA AGUIAR",
        "sobre_cargo": "ENGENHEIRO ELETRÔNICO · FUNDADOR DA ZAT ELECTRONIC",
        "sobre_texto": [
            "Projeto placas de circuito impresso — do esquemático ao layout —",
            "e desenvolvo o firmware que roda nelas.",
            "Trabalho com ESP32, STM32, PIC, Arduino e RP2040, IoT,",
            "instrumentação e IA aplicada à engenharia.",
        ],
        "sobre_tags": ["PCB", "FIRMWARE", "IoT", "INSTRUMENTAÇÃO"],
        "cards": [
            ("pcb", "PROJETO DE PCB", ["Esquemático, layout", "e stackup em KiCad"]),
            ("fw", "FIRMWARE", ["C/C++ para ESP32,", "STM32, PIC e RP2040"]),
            ("iot", "IoT", ["Wi-Fi, BLE, MQTT,", "OTA e dashboards"]),
            ("app", "APPS DESKTOP", ["Python + PySide6", "para bancada e testes"]),
        ],
        "titulos": [
            ("titulo-sobre", "01", "Sobre mim"),
            ("titulo-faco", "02", "O que eu faço"),
            ("titulo-experiencia", "03", "Experiência"),
            ("titulo-formacao", "04", "Formação e bancada"),
            ("titulo-zat", "05", "ZAT ELECTRONIC"),
            ("titulo-tecnologias", "06", "Tecnologias"),
            ("titulo-atividade", "07", "Atividade"),
            ("titulo-contato", "08", "Contato"),
        ],
        "experiencia": [
            ("ENGENHEIRO DE DESENVOLVIMENTO DE HARDWARE", "MEGABRAS IND. ELETRÔNICA LTDA", "JUL 2026 — ATUAL", True,
             ["Esquemáticos eletrônicos e layout de PCB",
              "Microcontroladores PIC e Analog Devices · KiCad e Proteus",
              "Testes funcionais e validação de protótipos"]),
            ("ENGENHEIRO ELETRÔNICO", "ZAT ELECTRONIC", "JAN 2016 — ATUAL", True,
             ["Esquemáticos e layout de PCB · ESP32, PIC e ATMEGA",
              "Firmware embarcado em C/C++ e Python",
              "Projetos open source para a comunidade maker"]),
            ("ANALISTA DE PRODUÇÃO", "AUTOPASS S.A.", "AGO 2022 — JUN 2025", False,
             ["Parametrizações e regras de negócio",
              "Treinamento de clientes em hardware embarcado e leitor MIFARE",
              "Jigas de teste e suporte à engenharia de hardware e firmware"]),
            ("TÉCNICO ELETRÔNICO", "VIAÇÃO URUBUPUNGÁ LTDA", "MAI 2013 — ABR 2022", False,
             ["Instalação de hardware embarcado e validadores MIFARE",
              "Câmeras embarcadas, GPS, telemetria em rede CAN e Wi-Fi"]),
        ],
        "formacao": [
            ("BACHARELADO EM ENGENHARIA ELÉTRICA", "ÊNFASE EM ELETRÔNICA", "UNIP — UNIVERSIDADE PAULISTA", "2017 — 2021 · CREA ATIVO"),
            ("TÉCNICO EM ELETROELETRÔNICA", "", "ITB — INSTITUTO TÉCNICO DE BARUERI", "2010 — 2012"),
        ],
        "bancada": ["OSCILOSCÓPIO", "MULTÍMETRO", "FONTE DE BANCADA", "ANALISADOR LÓGICO",
                    "CIRCUITOS DIGITAIS", "CIRCUITOS ANALÓGICOS", "Wi-Fi · ETHERNET · BLUETOOTH"],
        "idiomas": "PORTUGUÊS NATIVO · INGLÊS TÉCNICO",
        "filosofia": ["Não basta projetar o hardware.", "Precisa dar vida a ele.",
                      "Do esquemático ao firmware — esse é o caminho."],
        "cta_titulo": "VAMOS CONVERSAR?",
        "cta_sub": "Projetos de hardware, PCB e firmware — do esquemático ao produto.",
        "cta_info": "CONTATO@ZATELECTRONIC.COM.BR",
        "cta_botao": "FALE COMIGO",
        "rodape": "KENNETH ZAT · ENGENHEIRO ELETRÔNICO · FUNDADOR DA ZAT ELECTRONIC",
        "bloco_zat": True,
    },
    "org": {
        "saida": RAIZ / "profile" / "assets",
        "header_titulo": "",
        "header_sub": "HARDWARE · FIRMWARE · IoT · AUTOMAÇÃO",
        "header_dest": "DO ESQUEMÁTICO AO FIRMWARE",
        "header_info": "OSASCO/SP · BRASIL",
        "header_rod_esq": "PROJETOS OPEN SOURCE",
        "header_rod_dir": "ZATELECTRONIC.GITHUB.IO",
        "header_logo": True,
        "sobre_monograma": None,
        "sobre_nome": "ZAT ELECTRONIC",
        "sobre_cargo": "ELETRÔNICA · IoT · AUTOMAÇÃO · INSTRUMENTAÇÃO",
        "sobre_texto": [
            "Desenvolvemos soluções completas em eletrônica: projeto de PCB,",
            "firmware embarcado e integração entre hardware e software —",
            "da ideia ao protótipo testado em bancada.",
            "Mantemos projetos open source de placas, shields, módulos e firmware.",
        ],
        "sobre_tags": ["PCB", "FIRMWARE", "IoT", "OPEN SOURCE"],
        "cards": [
            ("pcb", "PROJETO DE PCB", ["Esquemático, layout", "e stackup em KiCad"]),
            ("fw", "FIRMWARE", ["ESP32, STM32, PIC,", "Arduino e RP2040"]),
            ("iot", "IoT & AUTOMAÇÃO", ["Wi-Fi, BLE, MQTT,", "OTA e dashboards"]),
            ("lab", "PROTÓTIPO & TESTES", ["Montagem, depuração", "e validação em bancada"]),
        ],
        "titulos": [
            ("titulo-sobre", "01", "Sobre a ZAT ELECTRONIC"),
            ("titulo-servicos", "02", "Serviços"),
            ("titulo-projetos", "03", "Projetos open source"),
            ("titulo-placas", "04", "Nossas placas"),
            ("titulo-tecnologias", "05", "Tecnologias"),
            ("titulo-contato", "06", "Contato"),
        ],
        "cta_titulo": "TEM UM PROJETO EM MENTE?",
        "cta_sub": "PCB, firmware e IoT sob medida — do esquemático ao produto final.",
        "cta_info": "CONTATO@ZATELECTRONIC.COM.BR",
        "cta_botao": "FALE CONOSCO",
        "rodape": "KENNETH PEREIRA AGUIAR TECNOLOGIA · OSASCO/SP · BRASIL",
        "bloco_zat": False,
    },
}


# ------------------------------------------------------------------ utilitários
def svg(alt, corpo, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{L}" height="{alt}" '
            f'viewBox="0 0 {L} {alt}">\n<defs>{defs}</defs>\n{corpo}\n</svg>\n')


def t(x, y, s, tam=16, cor=BRANCO, peso="normal", anc="start", fonte=TEXTO, esp=0, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fonte}" font-size="{tam}" font-weight="{peso}" '
            f'fill="{cor}" text-anchor="{anc}" letter-spacing="{esp}" {extra}>{escape(s)}</text>')


def png64(nome):
    arq = LOGOS / nome
    if not arq.exists():
        print(f"AVISO: {arq} não encontrado — espaço da imagem fica vazio.")
        return None
    return "data:image/png;base64," + base64.b64encode(arq.read_bytes()).decode("ascii")


def imagem(nome, x, y, w, h):
    d = png64(nome)
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{d}"/>' if d else ""


def fundo(alt, raio=16, grad="gFundo"):
    return (f'<rect x="1" y="1" width="{L-2}" height="{alt-2}" rx="{raio}" fill="url(#{grad})" '
            f'stroke="{N700}" stroke-width="2"/>')


DEFS_BASE = f"""
<linearGradient id="gFundo" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{N950}"/><stop offset="1" stop-color="{N900}"/></linearGradient>
<linearGradient id="gCard" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{N800}"/><stop offset="1" stop-color="{N900}"/></linearGradient>
<linearGradient id="gLinha" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{CIANO}"/><stop offset="1" stop-color="{CIANO}" stop-opacity="0"/></linearGradient>
<radialGradient id="gBrilho"><stop offset="0" stop-color="{CIANO}" stop-opacity=".55"/>
  <stop offset="1" stop-color="{CIANO}" stop-opacity="0"/></radialGradient>
"""


def trilha(x, y, sentido=1, comp=60, cor=N700, pad=CIANO):
    """Motivo gráfico da marca: trilha a 45° terminando em pad redondo."""
    x2 = x + sentido * comp
    x3 = x2 + sentido * 20
    return (f'<path d="M{x} {y} H{x2} L{x3} {y+20}" stroke="{cor}" stroke-width="3" fill="none" '
            f'stroke-linecap="round"/><circle cx="{x3+sentido*5}" cy="{y+25}" r="6" fill="{N950}" '
            f'stroke="{pad}" stroke-width="3"/>')


# --------------------------------------------------------------- placa (header)
def placa_pcb(ox, oy, w=320, h=230):
    """Placa de circuito com chip, trilhas e sinais percorrendo as trilhas."""
    rnd = random.Random(7)
    o = []
    # sombra / brilho
    o.append(f'<ellipse cx="{ox+w/2}" cy="{oy+h/2}" rx="{w*0.62}" ry="{h*0.62}" fill="url(#gBrilho)" opacity=".35">'
             f'<animate attributeName="opacity" values=".2;.45;.2" dur="4s" repeatCount="indefinite"/></ellipse>')
    # placa
    o.append(f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" rx="16" fill="{N800}" stroke="{CIANO}" stroke-width="2"/>')
    o.append(f'<rect x="{ox+8}" y="{oy+8}" width="{w-16}" height="{h-16}" rx="11" fill="none" stroke="{N600}" stroke-width="1" stroke-dasharray="3 5" opacity=".6"/>')
    # furos de fixação
    for fx, fy in [(ox+18, oy+18), (ox+w-18, oy+18), (ox+18, oy+h-18), (ox+w-18, oy+h-18)]:
        o.append(f'<circle cx="{fx}" cy="{fy}" r="7" fill="{N950}" stroke="{CIANO_CL}" stroke-width="2"/>')
    # chip central
    cx, cy, cs = ox + w * 0.46, oy + h * 0.46, 64
    trilhas = []
    passo = cs / 5
    topo, base = cy - cs/2, cy + cs/2
    esq, dir_ = cx - cs/2, cx + cs/2
    for i in range(4):
        py = topo + passo*(i+1)          # pinos laterais (de cima para baixo)
        px = esq + passo*(i+1)           # pinos de cima/baixo (da esquerda para a direita)
        # esquerda: sai para a esquerda e desce (pino de cima vai mais longe -> sem cruzamento)
        xe = ox + 48 + i*14
        trilhas.append((f"M{esq-9} {py} H{xe+20} L{xe} {py+20} V{oy+h-52}", "e"))
        # direita: sai para a direita e sobe
        xd = dir_ + 34 + i*14
        trilhas.append((f"M{dir_+9} {py} H{xd} L{xd+20} {py-20} V{oy+40}", "d"))
        # baixo: desce e vira para a direita (pino da esquerda vira mais embaixo)
        yb = base + 22 + (3-i)*12
        trilhas.append((f"M{px} {base+9} V{yb-12} L{px+12} {yb} H{ox+w-46}", "b"))
        # cima: sobe direto até a borda
        trilhas.append((f"M{px} {topo-9} V{oy+36}", "c"))
    for d, _ in trilhas:
        o.append(f'<path d="{d}" stroke="{N600}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    # pads nas pontas
    for d, _ in trilhas:
        partes = d.replace("M", "").replace("H", " H").replace("V", " V").replace("L", " L").split()
        # calcula o ponto final percorrendo os comandos
        x, y = map(float, partes[0:2]); k = 2
        while k < len(partes):
            c = partes[k]
            if c.startswith("H"):
                x = float(c[1:]); k += 1
            elif c.startswith("V"):
                y = float(c[1:]); k += 1
            elif c.startswith("L"):
                x = float(c[1:]); y = float(partes[k+1]); k += 2
            else:
                k += 1
        o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{N950}" stroke="{CIANO_CL}" stroke-width="2"/>')
    # sinais correndo nas trilhas
    for i, (d, _) in enumerate(trilhas):
        dur = 1.6 + rnd.random() * 1.6
        beg = rnd.random() * 2
        o.append(f'<circle r="3.5" fill="{CIANO}"><animateMotion dur="{dur:.2f}s" begin="{beg:.2f}s" '
                 f'repeatCount="indefinite" path="{d}"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur:.2f}s" begin="{beg:.2f}s" repeatCount="indefinite"/></circle>')
    # pinos do chip
    for i in range(4):
        q = passo*(i+1)
        o.append(f'<rect x="{cx-cs/2-9}" y="{cy-cs/2+q-3}" width="9" height="6" fill="{CIANO_CL}"/>')
        o.append(f'<rect x="{cx+cs/2}" y="{cy-cs/2+q-3}" width="9" height="6" fill="{CIANO_CL}"/>')
        o.append(f'<rect x="{cx-cs/2+q-3}" y="{cy+cs/2}" width="6" height="9" fill="{CIANO_CL}"/>')
        o.append(f'<rect x="{cx-cs/2+q-3}" y="{cy-cs/2-9}" width="6" height="9" fill="{CIANO_CL}"/>')
    o.append(f'<rect x="{cx-cs/2}" y="{cy-cs/2}" width="{cs}" height="{cs}" rx="6" fill="{N950}" stroke="{N600}" stroke-width="2"/>')
    o.append(f'<circle cx="{cx-cs/2+10}" cy="{cy-cs/2+10}" r="3" fill="{N600}"/>')
    o.append(t(cx, cy+2, "ZAT", 18, CIANO, "bold", "middle", ROTULO, 2))
    o.append(t(cx, cy+18, "MCU", 9, CIANO_CL, "normal", "middle", MONO, 2))
    # LEDs
    leds = [(ox+44, oy+20, OK, "1.2s"), (ox+64, oy+20, CIANO, "0.8s")]
    for lx, ly, cor, dur in leds[:2]:
        o.append(f'<rect x="{lx-6}" y="{ly-4}" width="12" height="8" rx="2" fill="{N950}" stroke="{N600}"/>')
        o.append(f'<circle cx="{lx}" cy="{ly}" r="7" fill="{cor}" opacity=".35"><animate attributeName="opacity" values=".1;.6;.1" dur="{dur}" repeatCount="indefinite"/></circle>')
        o.append(f'<circle cx="{lx}" cy="{ly}" r="2.5" fill="{cor}"><animate attributeName="opacity" values=".3;1;.3" dur="{dur}" repeatCount="indefinite"/></circle>')
    # barra de pinos (header) na borda inferior
    for i in range(6):
        hx = ox + 44 + i * 14
        o.append(f'<rect x="{hx-5}" y="{oy+h-24}" width="10" height="10" fill="{N950}" stroke="{N600}"/>'
                 f'<circle cx="{hx}" cy="{oy+h-19}" r="2.2" fill="{CIANO_CL}"/>')
    # serigrafia
    o.append(t(ox+w-34, oy+h-12, "ZAT ELECTRONIC · REV 2", 9, CIANO_CL, "normal", "end", MONO, 1, 'opacity=".8"'))
    return "\n".join(o)


# ------------------------------------------------------------------------ peças
def header(p):
    alt = 330
    o = [fundo(alt, 18)]
    o.append(f'<rect x="34" y="70" width="4" height="150" rx="2" fill="{CIANO}"/>')
    if p["header_logo"]:
        o.append(imagem("logo-branca.png", 54, 46, 330, 160))
        y0 = 236
        o.append(t(56, y0, p["header_sub"], 17, BRANCO, "bold", fonte=ROTULO, esp=2))
        o.append(t(56, y0+26, p["header_dest"], 15, CIANO, "bold", fonte=ROTULO, esp=2))
    else:
        o.append(imagem("simbolo-branco.png", 54, 40, 44, 48))
        o.append(t(56, 140, p["header_titulo"], 54, BRANCO, "bold", fonte=ROTULO, esp=2))
        o.append(t(58, 172, p["header_sub"], 19, BRANCO, "bold", fonte=ROTULO, esp=3))
        o.append(t(58, 200, p["header_dest"], 17, CIANO, "bold", fonte=ROTULO, esp=2))
        o.append(t(58, 226, p["header_info"], 13, CIANO_CL, "normal", fonte=TEXTO, esp=1))
    # linha inferior com cursor animado
    o.append(f'<rect x="56" y="282" width="440" height="2" fill="{N700}"/>')
    o.append(f'<rect x="56" y="281" width="70" height="4" rx="2" fill="{CIANO}">'
             f'<animate attributeName="x" values="56;426;56" dur="6s" repeatCount="indefinite"/></rect>')
    o.append(t(56, 308, p["header_rod_esq"], 11, CIANO_CL, "bold", fonte=ROTULO, esp=3))
    o.append(t(496, 308, p["header_rod_dir"], 11, CIANO_CL, "bold", "end", ROTULO, 3))
    o.append(placa_pcb(548, 48))
    return svg(alt, "\n".join(o), DEFS_BASE)


def titulo(num, nome):
    alt = 66
    o = [f'<rect x="1" y="1" width="{L-2}" height="{alt-2}" rx="12" fill="{N950}" stroke="{N700}" stroke-width="2"/>',
         f'<rect x="16" y="15" width="50" height="36" rx="8" fill="{CIANO}"/>',
         t(41, 40, num, 19, N900, "bold", "middle", ROTULO),  # texto sobre ciano = Navy
         t(82, 42, nome.upper(), 24, BRANCO, "bold", fonte=ROTULO, esp=2)]
    x0, x1, y = 560, 860, 33
    o.append(f'<path d="M{x0} {y} H{x1}" stroke="{N700}" stroke-width="2"/>')
    o.append(f'<circle cx="{x1+8}" cy="{y}" r="6" fill="{N950}" stroke="{CIANO}" stroke-width="3"/>')
    o.append(f'<rect x="{x0}" y="{y-2}" width="60" height="4" rx="2" fill="url(#gLinha)">'
             f'<animate attributeName="x" values="{x0};{x1-60};{x0}" dur="5s" repeatCount="indefinite"/></rect>')
    return svg(alt, "\n".join(o), DEFS_BASE)


def sobre(p):
    alt = 250
    o = [fundo(alt)]
    cx, cy = 126, 125
    if p["sobre_monograma"]:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{N700}" stroke-width="2"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{CIANO}" stroke-width="4" '
                 f'stroke-dasharray="90 375" stroke-linecap="round">'
                 f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="6s" repeatCount="indefinite"/></circle>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="60" fill="{N800}" stroke="{CIANO}" stroke-width="2"/>')
        o.append(t(cx, cy+16, p["sobre_monograma"], 46, BRANCO, "bold", "middle", ROTULO, 2))
    else:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="78" fill="url(#gBrilho)" opacity=".5">'
                 f'<animate attributeName="r" values="70;84;70" dur="4s" repeatCount="indefinite"/></circle>')
        o.append(imagem("simbolo-branco.png", cx-55, cy-60, 110, 120))
    x = 250
    o.append(t(x, 56, p["sobre_nome"], 26, BRANCO, "bold", fonte=ROTULO, esp=1))
    o.append(t(x, 80, p["sobre_cargo"], 13, CIANO, "bold", fonte=ROTULO, esp=1.5))
    for i, l in enumerate(p["sobre_texto"]):
        o.append(t(x, 114 + i*24, l, 15.5, BRANCO))
    tx = x
    for tag in p["sobre_tags"]:
        w = 18 + len(tag) * 8.6
        o.append(f'<rect x="{tx}" y="206" width="{w}" height="26" rx="13" fill="none" stroke="{CIANO}" stroke-width="1.5"/>')
        o.append(t(tx + w/2, 224, tag, 12, CIANO, "bold", "middle", ROTULO, 1))
        tx += w + 10
    return svg(alt, "\n".join(o), DEFS_BASE)


def icone(tipo, cx, cy):
    """Ícones desenhados em traço, com pequenas animações."""
    s = f'stroke="{CIANO}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if tipo == "pcb":
        o = f'<rect x="{cx-22}" y="{cy-22}" width="44" height="44" rx="6" {s}/>'
        for i in (-12, 0, 12):
            o += (f'<path d="M{cx-22} {cy+i} H{cx-34} M{cx+22} {cy+i} H{cx+34} '
                  f'M{cx+i} {cy-22} V{cy-34} M{cx+i} {cy+22} V{cy+34}" {s}/>')
        o += (f'<circle cx="{cx}" cy="{cy}" r="7" fill="{CIANO}">'
              f'<animate attributeName="opacity" values=".3;1;.3" dur="1.6s" repeatCount="indefinite"/></circle>')
        return o
    if tipo == "fw":
        return (f'<path d="M{cx-14} {cy-18} L{cx-32} {cy} L{cx-14} {cy+18} M{cx+14} {cy-18} L{cx+32} {cy} '
                f'L{cx+14} {cy+18}" {s}/><path d="M{cx+6} {cy-24} L{cx-6} {cy+24}" {s}/>'
                f'<rect x="{cx+36}" y="{cy+12}" width="10" height="3" fill="{CIANO}">'
                f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    if tipo == "iot":
        o = f'<circle cx="{cx}" cy="{cy+20}" r="5" fill="{CIANO}"/>'
        for i, r in enumerate((14, 26, 38)):
            o += (f'<path d="M{cx-r*0.75} {cy+20-r*0.66} A{r} {r} 0 0 1 {cx+r*0.75} {cy+20-r*0.66}" {s}>'
                  f'<animate attributeName="opacity" values="0.15;1;0.15" dur="1.8s" begin="{i*0.3}s" repeatCount="indefinite"/></path>')
        return o
    if tipo == "lab":
        return (f'<rect x="{cx-34}" y="{cy-24}" width="68" height="48" rx="6" {s}/>'
                f'<path d="M{cx-26} {cy} Q{cx-17} {cy-18} {cx-9} {cy} T{cx+9} {cy} T{cx+26} {cy}" '
                f'stroke="{CIANO}" stroke-width="2.5" fill="none" stroke-dasharray="80" stroke-dashoffset="0">'
                f'<animate attributeName="stroke-dashoffset" values="0;80;0;0" dur="2.4s" repeatCount="indefinite"/></path>')
    if tipo == "app":
        return (f'<rect x="{cx-32}" y="{cy-24}" width="64" height="48" rx="6" {s}/>'
                f'<path d="M{cx-32} {cy-12} H{cx+32}" {s}/>'
                f'<circle cx="{cx-24}" cy="{cy-18}" r="2" fill="{CIANO}"/><circle cx="{cx-17}" cy="{cy-18}" r="2" fill="{CIANO}"/>'
                f'<rect x="{cx-22}" y="{cy-2}" width="10" height="18" fill="{CIANO}"><animate attributeName="height" values="6;18;6" dur="1.4s" repeatCount="indefinite"/></rect>'
                f'<rect x="{cx-6}" y="{cy-2}" width="10" height="18" fill="{CIANO_CL}"><animate attributeName="height" values="18;8;18" dur="1.4s" repeatCount="indefinite"/></rect>'
                f'<rect x="{cx+10}" y="{cy-2}" width="10" height="18" fill="{CIANO}"><animate attributeName="height" values="10;16;10" dur="1.4s" repeatCount="indefinite"/></rect>')
    return ""


def cards(p):
    itens = p["cards"]
    alt, gap, m = 230, 16, 18
    o = [fundo(alt)]
    w = (L - 2*m - gap*(len(itens)-1)) / len(itens)
    for i, (tipo, nome, desc) in enumerate(itens):
        x = m + i*(w+gap)
        o.append(f'<rect x="{x}" y="18" width="{w}" height="{alt-36}" rx="12" fill="url(#gCard)" stroke="{N700}" stroke-width="1.5"/>')
        o.append(f'<rect x="{x+14}" y="18" width="40" height="3" rx="1.5" fill="{CIANO}">'
                 f'<animate attributeName="width" values="40;{w-28:.0f};40" dur="5s" begin="{i*0.6}s" repeatCount="indefinite"/></rect>')
        o.append(icone(tipo, x + w/2, 82))
        o.append(t(x + w/2, 148, nome, 16, BRANCO, "bold", "middle", ROTULO, 1.5))
        o.append(f'<rect x="{x+w/2-14}" y="157" width="28" height="3" rx="1.5" fill="{CIANO}"/>')
        for j, d in enumerate(desc):
            o.append(t(x + w/2, 180 + j*18, d, 12.5, CIANO_CL, "normal", "middle"))
    return svg(alt, "\n".join(o), DEFS_BASE)


def bloco_zat(p):
    alt = 250
    o = [fundo(alt)]
    o.append(f'<path d="M1 17 Q1 1 17 1 H330 V{alt-1} H17 Q1 {alt-1} 1 {alt-17} Z" fill="{N800}"/>')
    o.append(imagem("logo-branca.png", 40, 54, 250, 121))
    o.append(f'<rect x="125" y="190" width="80" height="3" rx="1.5" fill="{CIANO}"/>')
    o.append(t(165, 220, "OSASCO · SP · BRASIL", 11, CIANO_CL, "bold", "middle", ROTULO, 3))
    x = 370
    o.append(t(x, 66, "MINHA EMPRESA", 13, CIANO, "bold", fonte=ROTULO, esp=3))
    o.append(t(x, 98, "Projeto de PCB, firmware embarcado,", 17, BRANCO))
    o.append(t(x, 124, "IoT e automação — do esquemático ao", 17, BRANCO))
    o.append(t(x, 150, "protótipo testado em bancada.", 17, BRANCO))
    o.append(t(x, 182, "Projetos open source: placas, shields,", 14, CIANO_CL))
    o.append(t(x, 202, "módulos e firmware.", 14, CIANO_CL))
    o.append(trilha(L-1, 30, -1, 50))
    o.append(trilha(L-1, 190, -1, 30))
    return svg(alt, "\n".join(o), DEFS_BASE)


def contato(p):
    alt = 170
    o = [fundo(alt)]
    o.append(t(44, 62, p["cta_titulo"], 28, BRANCO, "bold", fonte=ROTULO, esp=2))
    o.append(t(44, 92, p["cta_sub"], 15, CIANO_CL))
    o.append(t(44, 126, p["cta_info"], 14, CIANO, "bold", fonte=ROTULO, esp=3))
    bx, by, bw, bh = 640, 58, 220, 56
    o.append(f'<rect x="{bx-6}" y="{by-6}" width="{bw+12}" height="{bh+12}" rx="{(bh+12)/2}" fill="none" stroke="{CIANO}" stroke-width="2">'
             f'<animate attributeName="opacity" values="0;.8;0" dur="2.4s" repeatCount="indefinite"/></rect>')
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh/2}" fill="{CIANO}"/>')
    o.append(t(bx + bw/2 - 12, by + 36, p["cta_botao"], 18, N900, "bold", "middle", ROTULO, 2))
    ax = bx + bw - 40
    o.append(f'<path d="M{ax} {by+28} H{ax+18} M{ax+11} {by+21} L{ax+18} {by+28} L{ax+11} {by+35}" '
             f'stroke="{N900}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round">'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;4 0;0 0" dur="1.2s" repeatCount="indefinite"/></path>')
    return svg(alt, "\n".join(o), DEFS_BASE)


def footer(p):
    alt = 150
    o = [fundo(alt, 16)]
    o.append(f'<rect x="80" y="20" width="{L-160}" height="2" fill="{N700}"/>')
    o.append(f'<rect x="80" y="19" width="60" height="4" rx="2" fill="{CIANO}">'
             f'<animate attributeName="x" values="80;{L-140};80" dur="7s" repeatCount="indefinite"/></rect>')
    o.append(imagem("logo-branca.png", L/2 - 80, 34, 160, 78))
    o.append(t(L/2, 132, p["rodape"], 11, CIANO_CL, "bold", "middle", ROTULO, 2.5))
    o.append(trilha(1, 40, 1, 40))
    o.append(trilha(L-1, 40, -1, 40))
    return svg(alt, "\n".join(o), DEFS_BASE)



def experiencia(p):
    itens = p["experiencia"]
    alt_item = [40 + 24*len(i[4]) + 22 for i in itens]
    alt = 40 + sum(alt_item)
    o = [fundo(alt)]
    xl = 70
    o.append(f'<rect x="{xl-1}" y="40" width="2" height="{alt-80}" fill="{N700}"/>')
    o.append(f'<rect x="{xl-2}" y="40" width="4" height="60" rx="2" fill="url(#gLinhaV)">'
             f'<animate attributeName="y" values="40;{alt-100};40" dur="8s" repeatCount="indefinite"/></rect>')
    y = 40
    for k, (cargo, empresa, periodo, atual, tops) in enumerate(itens):
        cor = CIANO if atual else N600
        o.append(f'<circle cx="{xl}" cy="{y+10}" r="11" fill="{N950}" stroke="{cor}" stroke-width="3"/>')
        if atual:
            o.append(f'<circle cx="{xl}" cy="{y+10}" r="11" fill="none" stroke="{CIANO}" stroke-width="2">'
                     f'<animate attributeName="r" values="11;22" dur="2s" begin="{k*0.5}s" repeatCount="indefinite"/>'
                     f'<animate attributeName="opacity" values=".8;0" dur="2s" begin="{k*0.5}s" repeatCount="indefinite"/></circle>')
        o.append(f'<circle cx="{xl}" cy="{y+10}" r="4" fill="{cor}"/>')
        x = 110
        o.append(t(x, y+16, cargo, 18, BRANCO, "bold", fonte=ROTULO, esp=1))
        o.append(t(x, y+40, empresa, 14, CIANO if atual else CIANO_CL, "bold", fonte=ROTULO, esp=1.5))
        w = 18 + len(periodo)*7.6
        o.append(f'<rect x="{L-40-w}" y="{y-4}" width="{w}" height="26" rx="13" fill="{CIANO if atual else "none"}" stroke="{CIANO if atual else N600}" stroke-width="1.5"/>')
        o.append(t(L-40-w/2, y+14, periodo, 12, N900 if atual else CIANO_CL, "bold", "middle", ROTULO, 1))
        for j, tp in enumerate(tops):
            yy = y + 66 + j*24
            o.append(f'<rect x="{x}" y="{yy-8}" width="6" height="6" fill="{CIANO}" transform="rotate(45 {x+3} {yy-5})"/>')
            o.append(t(x+18, yy, tp, 14.5, BRANCO))
        y += alt_item[k]
    defs = DEFS_BASE + (f'<linearGradient id="gLinhaV" x1="0" y1="0" x2="0" y2="1">'
                        f'<stop offset="0" stop-color="{CIANO}" stop-opacity="0"/><stop offset=".5" stop-color="{CIANO}"/>'
                        f'<stop offset="1" stop-color="{CIANO}" stop-opacity="0"/></linearGradient>')
    return svg(alt, "\n".join(o), defs)


def formacao(p):
    alt = 312
    o = [fundo(alt)]
    m, gap = 18, 16
    w = (L - 2*m - gap) / 2
    for i, (curso, enf, inst, per) in enumerate(p["formacao"]):
        x = m + i*(w+gap)
        o.append(f'<rect x="{x}" y="18" width="{w}" height="150" rx="12" fill="url(#gCard)" stroke="{N700}" stroke-width="1.5"/>')
        # capelo
        cx, cy = x+42, 62
        o.append(f'<path d="M{cx-20} {cy} L{cx} {cy-10} L{cx+20} {cy} L{cx} {cy+10} Z" fill="{CIANO}"/>'
                 f'<path d="M{cx-11} {cy+5} V{cy+14} Q{cx} {cy+20} {cx+11} {cy+14} V{cy+5}" fill="none" stroke="{CIANO}" stroke-width="3"/>'
                 f'<path d="M{cx+18} {cy+1} V{cy+16}" stroke="{CIANO}" stroke-width="2"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></path>')
        o.append(t(x+80, 58, curso, 15.5, BRANCO, "bold", fonte=ROTULO, esp=1))
        if enf:
            o.append(t(x+80, 78, enf, 12.5, CIANO, "bold", fonte=ROTULO, esp=1.5))
        o.append(t(x+80, 118, inst, 13, CIANO_CL, "bold", fonte=ROTULO, esp=1))
        o.append(t(x+80, 142, per, 12.5, CIANO_CL, fonte=TEXTO))
    o.append(t(m, 204, "NA BANCADA", 13, CIANO, "bold", fonte=ROTULO, esp=3))
    tx, ty = m, 220
    for tag in p["bancada"]:
        w2 = 20 + len(tag) * 8.2
        if tx + w2 > L - m:
            tx, ty = m, ty + 38
        o.append(f'<rect x="{tx}" y="{ty}" width="{w2}" height="28" rx="14" fill="none" stroke="{CIANO}" stroke-width="1.5"/>')
        o.append(t(tx + w2/2, ty+19, tag, 12, BRANCO, "bold", "middle", ROTULO, 1))
        tx += w2 + 10
    o.append(t(L-m, 204, "IDIOMAS: " + p["idiomas"], 12, CIANO_CL, "bold", "end", ROTULO, 1.5))
    return svg(alt, "\n".join(o), DEFS_BASE)


def filosofia(p):
    alt = 160
    o = [fundo(alt)]
    o.append(t(52, 118, "\u201C", 110, CIANO, "bold", fonte="Georgia,serif", extra='opacity=".9"'))
    for i, l in enumerate(p["filosofia"]):
        o.append(t(140, 56 + i*30, l, 20 if i < 2 else 18, BRANCO if i < 2 else CIANO, "bold", fonte=ROTULO, esp=1))
    o.append(t(L-40, alt-24, "— KENNETH ZAT", 12, CIANO_CL, "bold", "end", ROTULO, 3))
    o.append(trilha(L-1, 20, -1, 40))
    return svg(alt, "\n".join(o), DEFS_BASE)


# Categorias da seção Tecnologias (mesmos nomes do site zatelectronic.com.br)
CATEGORIAS = [
    ("cat-hardware", "\u26A1", "DESIGN DE HARDWARE"),
    ("cat-ides", "\U0001F5A5\uFE0F", "IDES & AMBIENTES"),
    ("cat-plataformas", "\U0001F4BB", "PLATAFORMAS & HARDWARE"),
    ("cat-linguagens", "\U0001F4DD", "LINGUAGENS"),
    ("cat-ferramentas", "\U0001F6E0\uFE0F", "FERRAMENTAS & SO"),
]


def categoria(emoji, nome, k=0):
    """Subtítulo centralizado: emoji + nome em ciano mono, com trilhas animadas dos dois lados."""
    alt = 46
    larg_txt = 34 + len(nome) * 13.4
    x0, x1 = L/2 - larg_txt/2 - 4, L/2 + larg_txt/2 + 4
    o = []
    # trilhas laterais com pad (motivo da marca)
    o.append(f'<path d="M150 {alt/2} H{x0-14}" stroke="{N700}" stroke-width="2"/>')
    o.append(f'<path d="M{x1+14} {alt/2} H{L-150}" stroke="{N700}" stroke-width="2"/>')
    o.append(f'<circle cx="150" cy="{alt/2}" r="5" fill="none" stroke="{CIANO}" stroke-width="2.5"/>')
    o.append(f'<circle cx="{L-150}" cy="{alt/2}" r="5" fill="none" stroke="{CIANO}" stroke-width="2.5"/>')
    for xa, xb in ((x0-14, 156), (x1+14, L-156)):
        o.append(f'<circle r="3" cx="{xa}" cy="{alt/2}" fill="{CIANO}"><animate attributeName="cx" values="{xa};{xb}" '
                 f'dur="2.4s" begin="{k*0.3}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="1;0" dur="2.4s" begin="{k*0.3}s" repeatCount="indefinite"/></circle>')
    o.append(t(x0 + 4, alt/2 + 7, emoji, 18, BRANCO, fonte="'Segoe UI Emoji','Apple Color Emoji','Noto Color Emoji',sans-serif"))
    larg_nome = len(nome) * 13.4 - 4
    o.append(t(x0 + 36, alt/2 + 6, nome, 17, CIANO, "bold", fonte=MONO,
               extra=f'textLength="{larg_nome:.0f}" lengthAdjust="spacingAndGlyphs"'))
    return svg(alt, "\n".join(o), DEFS_BASE)


# Ícones das ferramentas que não têm ícone público colorido (Simple Icons/Devicon)
ICONES_TEXTO = [
    ("icone-mplab", "MPLAB", "#EE2223", "#9E1215"),  # MPLAB IDE (vermelho Microchip)
    ("icone-pic", "PIC", "#EE2223", "#9E1215"),      # Microchip PIC
]


def icone_texto(sigla, cor, cor_esc):
    """Ícone 64x64: quadrado arredondado na cor da marca, sigla e trilha com pad."""
    tam = 26 if len(sigla) <= 2 else (20 if len(sigla) <= 3 else 13)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">'
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{cor}"/>'
            f'<stop offset="1" stop-color="{cor_esc}"/></linearGradient></defs>'
            f'<rect x="2" y="2" width="60" height="60" rx="14" fill="url(#g)"/>'
            f'<path d="M10 50 H22 L28 44" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
            f'<circle cx="31" cy="41" r="3.2" fill="none" stroke="#FFFFFF" stroke-opacity=".8" stroke-width="2"/>'
            f'<text x="32" y="{34 if len(sigla) <= 3 else 33}" font-family="Arial,Helvetica,sans-serif" font-size="{tam}" '
            f'font-weight="bold" fill="#FFFFFF" text-anchor="middle" letter-spacing="{0.5 if len(sigla) > 3 else 0}">{sigla}</text>'
            f'</svg>\n')


def icone_chip():
    """Ícone genérico (chip) para ferramentas sem ícone público colorido."""
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
    s += f'<rect x="12" y="12" width="24" height="24" rx="4" fill="{N800}" stroke="{CIANO}" stroke-width="2.5"/>'
    for i in (17, 24, 31):
        s += (f'<path d="M12 {i} H5 M36 {i} H43 M{i} 12 V5 M{i} 36 V43" stroke="{CIANO}" '
              f'stroke-width="2.5" stroke-linecap="round"/>')
    s += f'<circle cx="24" cy="24" r="4" fill="{CIANO}"/></svg>\n'
    return s


# ------------------------------------------------------------------------------
def main():
    nome = sys.argv[1] if len(sys.argv) > 1 else ""
    if nome not in PERFIS:
        print("Uso: python tools/gerar_svgs.py [pessoal|org]")
        sys.exit(1)
    p = PERFIS[nome]
    saida = p["saida"]
    saida.mkdir(parents=True, exist_ok=True)
    arquivos = {"header.svg": header(p), "sobre.svg": sobre(p), "cards.svg": cards(p),
                "contato.svg": contato(p), "footer.svg": footer(p)}
    arquivos["icone-chip.svg"] = icone_chip()
    # Altium Designer: ícone oficial do Simple Icons v11 (CC0), colorido com a cor da marca
    alt_svg = LOGOS / "altiumdesigner.svg"
    if alt_svg.exists():
        arquivos["icone-altium.svg"] = alt_svg.read_text(encoding="utf-8").replace(
            "<svg ", '<svg width="64" height="64" fill="#A5915F" ', 1).strip() + "\n"
    for arq, sigla, cor, cor_esc in ICONES_TEXTO:
        arquivos[f"{arq}.svg"] = icone_texto(sigla, cor, cor_esc)
    for k, (arq, emo, nome_cat) in enumerate(CATEGORIAS):
        arquivos[f"{arq}.svg"] = categoria(emo, nome_cat, k)
    if p["bloco_zat"]:
        arquivos["zat.svg"] = bloco_zat(p)
    if "experiencia" in p:
        arquivos["experiencia.svg"] = experiencia(p)
        arquivos["formacao.svg"] = formacao(p)
        arquivos["filosofia.svg"] = filosofia(p)
    for arq, num, txt in p["titulos"]:
        arquivos[f"{arq}.svg"] = titulo(num, txt)
    for arq, conteudo in arquivos.items():
        (saida / arq).write_text(conteudo, encoding="utf-8")
        print(f"gerado: {(saida / arq).relative_to(RAIZ)}  ({len(conteudo)//1024} KB)")


if __name__ == "__main__":
    main()
