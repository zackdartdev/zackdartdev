"""Paleta ronin (sumi-e, carmesim e dourado) e helpers dos geradores de SVG do perfil."""
from html import escape

# tinta e papel
BG = "#0b0908"        # sumi: preto de tinta
PANEL = "#14100e"
PANEL2 = "#1c1613"
BORDER = "#33261f"
TEXT = "#efe7da"      # washi: papel de arroz
MUTED = "#8c7f71"

# acentos
CRIMSON = "#d32638"   # vermelho do selo hanko
BLOOD = "#7a0f1c"
GOLD = "#d4a64a"      # kin: dourado
AMBER = "#f0c35a"
MATCHA = "#9fb27c"
SAKURA = "#eaa3b4"
KAKI = "#e0743a"      # caqui
SILVER = "#c9c1b4"

# escala do heatmap (do vazio ao carmesim aceso)
HEAT = ["#1f1815", "#4a1018", "#7e1423", "#b81d31", "#f2566a"]

SANS = "'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'SF Mono',Menlo,monospace"
SERIF_JP = "'Noto Serif JP','Yu Mincho','Hiragino Mincho ProN','MS Mincho',serif"


def esc(s: str) -> str:
    return escape(str(s), quote=True)


def svg(w, h, body, title=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">\n'
        f"<title>{esc(title)}</title>\n{body}\n</svg>\n"
    )


def text(x, y, s, size=16, fill=TEXT, font=SANS, weight=400, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
    )


def chip(x, y, label, color=CRIMSON, size=12):
    """Etiqueta retangular (estilo fita de papel); devolve (svg, largura)."""
    w = int(len(label) * size * 0.62) + 20
    body = (
        f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="3" fill="{color}" fill-opacity=".10" '
        f'stroke="{color}" stroke-opacity=".5"/>'
        + text(x + w / 2, y + 16.5, label, size, color, MONO, 600, "middle")
    )
    return body, w


def chips(x, y, labels, color=CRIMSON, gap=8, size=12):
    out = []
    for lab in labels:
        b, w = chip(x, y, lab, color, size)
        out.append(b)
        x += w + gap
    return "".join(out)


def corners(w, h, pad=10, ln=14, color=BORDER):
    return (
        f'<path d="M{pad} {pad+ln} V{pad} H{pad+ln} M{w-pad-ln} {pad} H{w-pad} V{pad+ln} '
        f'M{pad} {h-pad-ln} V{h-pad} H{pad+ln} M{w-pad-ln} {h-pad} H{w-pad} V{h-pad-ln}" '
        f'fill="none" stroke="{color}" stroke-width="1.5"/>'
    )


def hanko(x, y, size, chars, color=CRIMSON, rotate=-4):
    """Selo vermelho quadrado com 1 a 4 kanji (colunas lidas da direita para a esquerda)."""
    s = size
    pad = s * 0.12
    inner = s - 2 * pad
    out = [f'<g transform="rotate({rotate} {x + s/2} {y + s/2})">',
           f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.08:.1f}" fill="{color}" fill-opacity=".92"/>',
           f'<rect x="{x+pad*0.45:.1f}" y="{y+pad*0.45:.1f}" width="{s-pad*0.9:.1f}" height="{s-pad*0.9:.1f}" '
           f'rx="{s*0.05:.1f}" fill="none" stroke="{BG}" stroke-width="{max(1.2, s*0.03):.1f}"/>']
    if len(chars) == 1:
        out.append(text(x + s / 2, y + s * 0.72, chars, round(s * 0.62, 1), BG, SERIF_JP, 900, "middle"))
    else:
        cols = [chars[i:i + 2] for i in range(0, len(chars), 2)]
        fs = inner * 0.46
        for ci, col in enumerate(cols):
            cx = x + s - pad - inner / (2 * len(cols)) * (2 * ci + 1)
            for ri, ch in enumerate(col):
                cy = y + pad + fs * (ri + 0.9) + (inner - fs * len(col)) / 2
                out.append(text(round(cx, 1), round(cy, 1), ch, round(fs, 1), BG, SERIF_JP, 900, "middle"))
    out.append("</g>")
    return "".join(out)


def brush(x, y, w, color=CRIMSON, h=6, delay=0.3, dur=0.9):
    """Pincelada horizontal que se desenha (traço de tinta afinando nas pontas)."""
    path = (f"M{x} {y} C{x + w*0.2:.1f} {y - h:.1f} {x + w*0.7:.1f} {y - h*0.9:.1f} {x + w:.1f} {y - h*0.3:.1f} "
            f"C{x + w*0.7:.1f} {y + h*0.5:.1f} {x + w*0.25:.1f} {y + h*0.6:.1f} {x} {y}Z")
    cid = f"br{int(x)}_{int(y)}_{int(w)}"
    return (f'<clipPath id="{cid}"><rect x="{x-2}" y="{y-h*2}" width="0" height="{h*4}">'
            f'<animate attributeName="width" from="0" to="{w+4}" dur="{dur}s" begin="{delay}s" fill="freeze"/>'
            f'</rect></clipPath><path d="{path}" fill="{color}" clip-path="url(#{cid})"/>')


def seigaiha(pid, color=GOLD, opacity=0.06, r=18):
    """Padrão de ondas seigaiha para fundos."""
    rings = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}" fill="none" stroke="{color}" stroke-opacity="{opacity}"/>'
        for cx, cy in ((0, r), (r * 2, r), (r, r * 1.5), (r, r * 0.5)) for rr in (r * 0.95, r * 0.65, r * 0.35))
    return f'<pattern id="{pid}" width="{r*2}" height="{r}" patternUnits="userSpaceOnUse">{rings}</pattern>'
