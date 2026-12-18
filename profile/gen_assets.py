"""Gera os SVGs estáticos do perfil (banner, títulos, cards) no tema ronin.

Uso: python profile/gen_assets.py   (gera tudo dentro de profile/)
"""
from pathlib import Path

from theme import (AMBER, BG, BLOOD, BORDER, CRIMSON, GOLD, KAKI, MATCHA, MONO, MUTED, PANEL,
                   SAKURA, SANS, SERIF_JP, SILVER, TEXT, brush, chips, corners, esc, hanko, seigaiha, svg,
                   text)

OUT = Path(__file__).parent


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


# ----------------------------------------------------------------- header
PHRASES = [
    "rodando LLMs locais com Qwen e Ollama",
    "conectando APIs com OAuth 2.0",
    "trocando planilhas por painéis auditáveis",
    "desenvolvendo o Shu Island e o FFive Hub",
]


def typer(phrases, x, y, size=19, char_w=11.3):
    """Frases que se digitam e se apagam em ciclo (clipPath animado)."""
    slot = 3.5
    total = slot * len(phrases)
    clips, texts = [], []
    for i, p in enumerate(phrases):
        a, b = i * slot / total, (i * slot + 1.3) / total
        c, d = (i * slot + slot - 0.35) / total, (i * slot + slot) / total
        full = len(p) * char_w + 4
        kt = sorted({0.0, a, b, c, d, 1.0})
        vals = [0 if (k < a or k >= d or k == a or k > c) else full for k in kt]
        clips.append(
            f'<clipPath id="ty{i}"><rect x="{x}" y="{y-24}" height="34" width="0">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="linear" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(str(round(v, 1)) for v in vals)}"/>'
            f"</rect></clipPath>")
        texts.append(f'<g clip-path="url(#ty{i})">{text(x, y, p, size, TEXT, MONO)}</g>')
    return "".join(clips), "".join(texts)


def katana(x, y, length=430, angle=-24, delay=0.6):
    """Katana: lâmina com brilho, tsuba dourada e tsuka trançada."""
    blade = length * 0.68
    grip = length * 0.24
    lines = "".join(
        f'<path d="M{-grip + i*grip/6:.1f} -6 l{grip/12:.1f} 12 M{-grip + i*grip/6 + grip/12:.1f} -6 l{-grip/12:.1f} 12" '
        f'stroke="{GOLD}" stroke-width="1.4" opacity=".8"/>' for i in range(6))
    return f"""
<g transform="translate({x} {y}) rotate({angle})">
  <g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{delay}s" fill="freeze"/>
  <animateTransform attributeName="transform" type="translate" from="-60 0" to="0 0" dur="1.1s" begin="{delay}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/>
  <path d="M8 -4.2 L{blade:.0f} -4.2 Q{blade+22:.0f} -3 {blade+34:.0f} 3.5 L{blade:.0f} 4.2 L8 4.2Z" fill="url(#blade)"/>
  <path d="M8 1.2 L{blade:.0f} 1.2" stroke="#ffffff" stroke-opacity=".55" stroke-width=".8"/>
  <rect x="-2" y="-5.5" width="12" height="11" rx="1.5" fill="{GOLD}"/>
  <ellipse cx="-6" cy="0" rx="5" ry="17" fill="{BG}" stroke="{GOLD}" stroke-width="2.2"/>
  <rect x="{-grip-10:.0f}" y="-6.5" width="{grip:.0f}" height="13" rx="4" fill="#1a1210" stroke="{BLOOD}" stroke-width="1.2"/>
  {lines}
  <rect x="{-grip-18:.0f}" y="-7" width="10" height="14" rx="2.5" fill="{GOLD}"/>
  <path d="M{blade:.0f} -4 L{blade+34:.0f} 3.5" stroke="#fff" stroke-width="1.4" stroke-opacity="0">
    <animate attributeName="stroke-opacity" values="0;0;.9;0" keyTimes="0;.86;.93;1" dur="5s" begin="{delay+1.2}s" repeatCount="indefinite"/></path>
  </g>
</g>"""


def petals(n, w, h, seed=7):
    """Pétalas de sakura caindo em diagonal, cada uma com ritmo próprio."""
    out = []
    for i in range(n):
        k = (seed * (i + 3) * 37) % 100 / 100
        x0 = w * (0.45 + 0.55 * ((i * 0.37 + k) % 1))
        dur = 9 + 6 * k
        begin = -i * 1.7
        size = 4 + 3 * k
        out.append(
            f'<g><animateTransform attributeName="transform" type="translate" values="{x0:.0f} -20;{x0-180:.0f} {h+20}" '
            f'dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
            f'<ellipse rx="{size:.1f}" ry="{size*0.55:.1f}" fill="{SAKURA}" fill-opacity=".75">'
            f'<animateTransform attributeName="transform" type="rotate" values="0;360" dur="{3+2*k:.1f}s" repeatCount="indefinite"/>'
            f"</ellipse></g>")
    return "".join(out)


def header():
    W, H = 1200, 360
    clips, typed = typer(PHRASES, 96, 250)
    body = f"""
<defs>
  {seigaiha("wave", GOLD, .07, 20)}
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
  <mask id="wm"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <radialGradient id="glow" cx=".78" cy=".42" r=".45"><stop offset="0" stop-color="{CRIMSON}" stop-opacity=".22"/><stop offset="1" stop-color="{CRIMSON}" stop-opacity="0"/></radialGradient>
  <radialGradient id="sun" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#ef3b4c"/><stop offset="1" stop-color="{BLOOD}"/></radialGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{TEXT}"/><stop offset=".6" stop-color="#f4d9c8"/><stop offset="1" stop-color="{CRIMSON}"/></linearGradient>
  <linearGradient id="blade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f1ea"/><stop offset=".55" stop-color="{SILVER}"/><stop offset="1" stop-color="#7d776d"/></linearGradient>
  <clipPath id="rv"><rect x="0" y="0" width="0" height="{H}"><animate attributeName="width" from="0" to="700" dur="1.3s" begin=".15s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></rect></clipPath>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="10"/></clipPath>
  {clips}
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect width="{W}" height="{H}" fill="url(#wave)" mask="url(#wm)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>

<circle cx="935" cy="158" r="112" fill="url(#sun)" opacity="0">
  <animate attributeName="opacity" from="0" to=".95" dur="1.6s" begin=".1s" fill="freeze"/></circle>
<circle cx="935" cy="158" r="128" fill="none" stroke="{CRIMSON}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="560 260" stroke-linecap="round">
  <animateTransform attributeName="transform" type="rotate" from="0 935 158" to="360 935 158" dur="40s" repeatCount="indefinite"/></circle>
<path d="M700 300 C 760 262 820 280 880 262 S 990 238 1060 270 S 1160 250 1200 262 V{H} H700Z" fill="#120d0b" opacity=".95"/>
<path d="M760 {H} L880 230 L925 262 L975 206 L1075 300 L1120 {H}Z" fill="#17100e" stroke="{BORDER}"/>
<path d="M960 220 L975 206 L992 222 L982 218 L975 226 L968 218Z" fill="{TEXT}" opacity=".85"/>
{katana(812, 318, 440, -24)}
{petals(9, W, H)}

{text(1150, 100, "浪", 64, TEXT, SERIF_JP, 900, "middle", 'opacity=".92"')}
{text(1150, 170, "人", 64, TEXT, SERIF_JP, 900, "middle", 'opacity=".92"')}
{hanko(1124, 196, 52, "侍道")}

<circle cx="66" cy="52" r="4.5" fill="{CRIMSON}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>
{text(80, 57, "~/zackdartdev  ·  浪人  ·  Uberlândia, MG", 12.5, MUTED, MONO, 400, "start", 'letter-spacing="1.5"')}

<g clip-path="url(#rv)">
{text(58, 152, "Zack", 96, "url(#name)", SERIF_JP, 900, "start", 'letter-spacing="-1"')}
{text(300, 104, "ザ", 22, CRIMSON, SERIF_JP, 700, "middle")}
{text(300, 130, "ッ", 22, CRIMSON, SERIF_JP, 700, "middle")}
{text(300, 156, "ク", 22, CRIMSON, SERIF_JP, 700, "middle")}
</g>
{brush(60, 178, 240, CRIMSON, 7, .9, 1)}
<circle cx="318" cy="176" r="4" fill="{GOLD}" opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".3s" begin="1.8s" fill="freeze"/></circle>
{text(62, 212, "FUNDADOR · ZACKLAB   /   INTEGRAÇÃO DE SISTEMAS", 14, GOLD, MONO, 600, "start", 'letter-spacing="2.5"')}

{text(60, 251, "刀", 20, CRIMSON, SERIF_JP, 900)}
{typed}
{text(62, 300, "「 do processo ao código 」", 15, TEXT, SERIF_JP, 600, "start", 'opacity=".85"')}
{text(62, 326, "IA LOCAL · ERPs · CONTROLADORIA · AUTOMAÇÃO", 12, MUTED, MONO, 400, "start", 'letter-spacing="2.5"')}
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="{BORDER}"/>
"""
    save("header.svg", svg(W, H, body, "Zack — ronin da ZackLab: sistemas, IA local e gestão"))


# ----------------------------------------------------------------- titles
KANJI_NUM = ["一", "二", "三", "四", "五", "六", "七", "八"]


def title(slug, num, cmd, tag, seal):
    W, H = 880, 50
    prompt = "ronin@zack:~$ "
    cx = 58 + (len(prompt) + len(cmd)) * 9.05 + 4
    body = f"""
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="6" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="0" y="10" width="4" height="30" rx="1" fill="{CRIMSON}"/>
{text(30, 33, KANJI_NUM[int(num) - 1], 20, CRIMSON, SERIF_JP, 900, "middle")}
<text x="58" y="31" font-family="{MONO}" font-size="15"><tspan fill="{CRIMSON}">ronin</tspan><tspan fill="{MUTED}">@</tspan><tspan fill="{GOLD}">zack</tspan><tspan fill="{MUTED}">:~$ </tspan><tspan fill="{TEXT}" font-weight="700">{esc(cmd)}</tspan></text>
<rect x="{cx:.1f}" y="18" width="9" height="17" fill="{CRIMSON}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>
{text(W - 62, 30, tag, 11, MUTED, MONO, 400, "end", 'letter-spacing="2"')}
{hanko(W - 47, 9, 32, seal, CRIMSON, -3)}
"""
    save(f"title-{slug}.svg", svg(W, H, body, f"{num} / {cmd}"))


# ----------------------------------------------------------------- about
def about():
    W, H = 880, 330
    para = [
        "Fundador da ZackLab. Construo sistemas, workspaces corporativos e",
        "agentes de IA local que simplificam operações e transformam dados",
        "dispersos em decisão, com privacidade por design e LGPD.",
    ]
    rows = [
        ("AGORA", "ZackLab — IA local, ERPs e software sob medida", CRIMSON),
        ("ESTUDO", "MBA em Controladoria e Finanças Corporativas · IBMR", GOLD),
        ("CONSTRUINDO", "FFive Hub, GothamOS e Sly", MATCHA),
        ("INTERESSES", "Neurociência e neurotecnologia aplicadas à decisão", SAKURA),
        ("IDIOMAS", "Português · Inglês · 100% remoto", KAKI),
    ]
    out = [f"""<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="6"/></clipPath>
<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CRIMSON}" stop-opacity="0"/><stop offset="1" stop-color="{CRIMSON}" stop-opacity=".07"/></linearGradient></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="6" fill="{PANEL}" stroke="{BORDER}"/>
{corners(W, H, color=BLOOD)}
<g clip-path="url(#c)">
{text(W - 110, H - 30, "侍", 250, CRIMSON, SERIF_JP, 900, "middle", 'opacity=".07"')}
<rect x="0" y="-70" width="{W}" height="70" fill="url(#sc)"><animateTransform attributeName="transform" type="translate" values="0 0;0 {H+70}" dur="7s" repeatCount="indefinite"/></rect>
</g>"""]
    for i, line in enumerate(para):
        out.append(text(40, 52 + i * 28, line, 18, TEXT))
    out.append(f'<line x1="40" y1="134" x2="{W-40}" y2="134" stroke="{BORDER}"/>' + brush(40, 134, 90, CRIMSON, 5, .3, .8))
    for i, (k, v, c) in enumerate(rows):
        y = 172 + i * 32
        d = 0.4 + i * 0.15
        out.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{d:.2f}s" fill="freeze"/>'
            f'<rect x="42" y="{y-11}" width="10" height="10" rx="1.5" fill="{c}" transform="rotate(-4 47 {y-6})"/>'
            + text(64, y - 1, k, 12, c, MONO, 700, "start", 'letter-spacing="2"')
            + text(200, y, v, 16, TEXT)
            + "</g>")
    save("about-card.svg", svg(W, H, "\n".join(out), "Sobre Zack"))


# ----------------------------------------------------------------- achievements
def achievements():
    W, H = 880, 190
    cards = [
        ("30+", "EMPRESAS", "Atendidas", "B2B", "Apoio técnico e operacional", CRIMSON, "客"),
        ("75k", "R$", "Orçamento", "defendido", "Estruturação de ecossistema empresarial", GOLD, "金"),
        ("6", "PAÍSES", "Alcance", "BR US PT CH DE FR", "Atuação 100% remota", SAKURA, "旅"),
        ("0", "BYTES", "Na nuvem", "IA local", "Privacidade por design e LGPD", MATCHA, "無"),
    ]
    cw, gap = 205, 20
    out = []
    for i, (big, small, t1, t2, t3, c, kanji) in enumerate(cards):
        x = i * (cw + gap)
        d = 0.2 + i * 0.2
        out.append(f"""<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".5s" begin="{d:.1f}s" fill="freeze"/>
<animateTransform attributeName="transform" type="translate" from="0 12" to="0 0" dur=".5s" begin="{d:.1f}s" fill="freeze"/>
<rect x="{x+.5}" y=".5" width="{cw-1}" height="{H-1}" rx="6" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="{x}" y="0" width="{cw}" height="3" rx="1" fill="{c}"/>
{text(x + cw - 30, H - 18, kanji, 96, c, SERIF_JP, 900, "middle", 'opacity=".08"')}
<rect x="{x+22}" y="32" width="60" height="60" rx="5" fill="{c}" fill-opacity=".10" stroke="{c}" stroke-opacity=".7" stroke-width="2" transform="rotate(-4 {x+52} 62)"/>
<circle cx="{x+52}" cy="62" r="40" fill="none" stroke="{c}" stroke-opacity=".25" stroke-dasharray="3 6"><animateTransform attributeName="transform" type="rotate" from="0 {x+52} 62" to="360 {x+52} 62" dur="18s" repeatCount="indefinite"/></circle>
{text(x+52, 71 if len(big) < 3 else 69, big, 24 if len(big) < 3 else 19, c, SANS, 800, "middle")}
{text(x+104, 54, small, 11, c, MONO, 700, "start", 'letter-spacing="2.5"')}
{text(x+104, 78, t1, 16, TEXT, SANS, 700)}
{text(x+24, 124, t2, 12.5, MUTED, MONO)}
{''.join(text(x+24, 152 + j*19, ln, 13.5, TEXT) for j, ln in enumerate(wrap(t3, 23)))}
</g>""")
    save("achievements.svg", svg(W, H, "\n".join(out),
         "ZackLab em números: 30+ empresas atendidas, R$ 75k de orçamento defendido, 6 países, 0 bytes na nuvem"))


# ----------------------------------------------------------------- project cards
STATUS_COLORS = {"PÚBLICO": MATCHA, "EM CONSTRUÇÃO": KAKI, "PRIVADO": MUTED}


def project(slug, kicker, name, desc, stack, color, status, kanji, small=False):
    W = 430
    H = 186 if small else 230
    lines = wrap(desc, 50)[: (2 if small else 4)]
    st_color = STATUS_COLORS.get(status, MUTED)
    stw = len(status) * 7.2 + 26
    out = [f"""<defs><linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{color}" stop-opacity="0"/><stop offset=".5" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="6"/></clipPath>
<radialGradient id="gl" cx="1" cy="0" r=".9"><stop offset="0" stop-color="{color}" stop-opacity=".13"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="6" fill="{PANEL}" stroke="{BORDER}"/>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="url(#gl)"/>
{text(W - 70, H + 18, kanji, 150, color, SERIF_JP, 900, "middle", 'opacity=".07"')}
<rect x="-160" y="0" width="160" height="2" fill="url(#t)"><animate attributeName="x" values="-160;{W};{W}" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect>
</g>
<rect x="0" y="22" width="3" height="18" fill="{color}"/>
{text(24, 36, kicker, 11, color, MONO, 700, "start", 'letter-spacing="2.5"')}
{text(24, 70, name, 25, TEXT, SANS, 800)}
<rect x="{W-24-stw}" y="20" width="{stw}" height="22" rx="3" fill="{st_color}" fill-opacity=".10" stroke="{st_color}" stroke-opacity=".5"/>
<circle cx="{W-24-stw+12}" cy="31" r="3.5" fill="{st_color}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
{text(W-24-stw/2+6, 35, status, 10.5, st_color, MONO, 700, "middle", 'letter-spacing="1"')}"""]
    for i, line in enumerate(lines):
        out.append(text(24, 100 + i * 22, line, 14.5, "#c4b9aa"))
    out.append(chips(24, H - 44, stack, color, 7, 11))
    save(f"project-{slug}.svg", svg(W, H, "\n".join(out), f"{name}: {desc}"))


PUBLIC = [
    ("ffive", "SAAS · 12 ÁREAS MODULARES", "FFive Hub",
     "Workspace corporativo por profissão: engenharia, SINAPI/BDI, agro, SAP, PCP/PCM, controladoria, auditoria e jurídico (FFive Lex).",
     ["Next.js", "TypeScript", "SAP OData"], KAKI, "PÚBLICO", "五"),
    ("shu", "IA LOCAL · DESKTOP", "Shu Island",
     "Assistente de voz gratuito e offline-first que vive num notch no topo da tela, com Qwen3 e Whisper rodando localmente.",
     ["Qwen3", "Whisper", "HTML"], CRIMSON, "PÚBLICO", "声"),
    ("pulsetv", "STREAMING · MULTIPLATAFORMA", "PulseTV",
     "Player unificado multiplataforma com interface cinema 4K, visual Spatial Glass e perfis.",
     ["HTML", "JavaScript", "CSS"], SAKURA, "PÚBLICO", "映"),
    ("ashos", "STREAMING · TV", "AshOS TV",
     "Todos os streamings, TV ao vivo e YouTube num só lugar, sem anúncios.",
     ["JavaScript", "HTML", "CSS"], GOLD, "PÚBLICO", "灰"),
]
SMALL = [
    ("zacklab", "CONSULTORIA · SITE", "ZackLab",
     "Consultoria de IA local, automação de processos, ERPs e software sob medida.",
     ["CSS", "Vercel"], MATCHA, "PÚBLICO", "研"),
    ("portfolio", "PORTFÓLIO", "Portfólio",
     "Portfólio pessoal com projetos, stack e contato.",
     ["JavaScript", "Vercel"], MATCHA, "PÚBLICO", "作"),
]
BUILDING = [
    ("gotham", "DEEPTECH B2B · IA LOCAL", "GothamOS",
     "Camada executiva de IA local (Qwen/Ollama) para auditoria, contratos e ERPs, com 0 bytes enviados à nuvem e conformidade LGPD.",
     ["TypeScript", "Node.js", "Ollama"], AMBER, "EM CONSTRUÇÃO", "影"),
    ("sly", "NEUROTECNOLOGIA · PWA", "Sly",
     "Hub de performance cognitiva estilo streaming: neurobiologia, foco profundo e regulação circadiana em trilhas e microaulas.",
     ["PWA", "React", "TypeScript"], SAKURA, "EM CONSTRUÇÃO", "心"),
]


# ----------------------------------------------------------------- footer
def footer():
    W, H = 1200, 170
    body = f"""
<defs>
  <radialGradient id="sun" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#ef3b4c"/><stop offset="1" stop-color="{BLOOD}"/></radialGradient>
  <linearGradient id="mist" x1="0" x2="1"><stop offset="0" stop-color="{TEXT}" stop-opacity="0"/><stop offset=".5" stop-color="{TEXT}" stop-opacity=".10"/><stop offset="1" stop-color="{TEXT}" stop-opacity="0"/></linearGradient>
</defs>
<circle cx="600" cy="118" r="54" fill="url(#sun)" opacity=".9"/>
<path d="M0 170 L0 128 L140 98 L260 122 L420 84 L520 112 L600 90 L700 118 L860 80 L980 112 L1080 96 L1200 120 L1200 170Z" fill="#1a1210"/>
<path d="M0 170 L0 146 L180 126 L330 146 L480 120 L640 148 L800 124 L960 150 L1100 128 L1200 142 L1200 170Z" fill="#120c0a"/>
<rect x="-400" y="122" width="400" height="16" rx="8" fill="url(#mist)"><animate attributeName="x" values="-400;1200" dur="14s" repeatCount="indefinite"/></rect>
<rect x="-400" y="142" width="300" height="12" rx="6" fill="url(#mist)"><animate attributeName="x" values="1200;-400" dur="18s" repeatCount="indefinite"/></rect>
{petals(6, W, H, 3)}
<text x="600" y="34" text-anchor="middle" font-family="{MONO}" font-size="14"><tspan fill="{MATCHA}">✓</tspan><tspan fill="{MUTED}">  build passed · </tspan><tspan fill="{TEXT}">obrigado pela visita</tspan><tspan fill="{CRIMSON}"> ▌</tspan></text>
{text(600, 62, "一 期 一 会", 15, GOLD, SERIF_JP, 700, "middle", 'letter-spacing="6"')}
"""
    save("footer.svg", svg(W, H, body, "Obrigado pela visita — ichigo ichie"))


SECTIONS = [
    ("about", "01", "whoami", "SOBRE", "自己"),
    ("wins", "02", "cat numeros.log", "EM NÚMEROS", "数字"),
    ("projects", "03", "ls projetos/ --destaque", "PROJETOS", "作品"),
    ("building", "04", "git checkout em-construcao", "EM CONSTRUÇÃO", "修行"),
    ("stack", "05", "cat arsenal.json", "TECNOLOGIAS", "武器"),
    ("stats", "06", "git log --stat --all", "ATIVIDADE", "足跡"),
    ("contact", "07", "./contato.sh", "CONTATO", "連絡"),
]

if __name__ == "__main__":
    header()
    for section in SECTIONS:
        title(*section)
    about()
    achievements()
    for p in PUBLIC:
        project(*p)
    for p in SMALL:
        project(*p, small=True)
    for p in BUILDING:
        project(*p)
    footer()
    print("ok")
