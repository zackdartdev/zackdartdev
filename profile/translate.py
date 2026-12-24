"""Build all five GitHub README pages offline. Run python profile/translate.py."""
from pathlib import Path
from urllib.parse import quote
import re
import xml.etree.ElementTree as ET

import gen_assets

ROOT = Path(__file__).resolve().parent
LANGS = {"en": "English", "fr": "Français", "es": "Español", "pt-BR": "Português (Brasil)", "de": "Deutsch"}
BASE = "https://github.com/zackdartdev"
SITE = "https://zacklab.vercel.app"
GOTHAM = "https://gothamos-neural-studio.vercel.app"
TERRAFORM = "https://terraform-board-hub.vercel.app/apresentacao"
ADAMLET = "https://adamlet.vercel.app"
BANMYCOFFEE = "https://banmycoffee.vercel.app"
BECARE = "https://becare-hub.vercel.app"
PORT = "https://analystzack-dev.vercel.app"
MAIL = "contato.zacklab@gmail.com"


def catalog(name):
    rows = [s.split("|") for s in (ROOT / name).read_text(encoding="utf8").splitlines()]
    if rows[0] != list(LANGS) or any(len(row) != len(LANGS) or not all(row) for row in rows):
        raise ValueError(f"Missing translations in {name}")
    return dict(zip(LANGS, zip(*rows)))


def folder(lang):
    target = ROOT if lang == "en" else ROOT / "i18n" / lang
    target.mkdir(parents=True, exist_ok=True)
    return target


def filename(lang):
    return "README.md" if lang == "en" else f"README.{lang}.md"


def page(lang, t):
    prefix = folder(lang).relative_to(ROOT.parent).as_posix()
    def image(slug, alt, width="880"):
        return f'<img src="{prefix}/{slug}.svg" width="{width}" alt="{alt}" />'
    def link(url, label):
        return f'<a href="{url}">{label}</a>'
    def badge(url, label, logo, color, bg="14100e"):
        src = f'https://img.shields.io/badge/{quote(label.upper())}-{bg}?style=for-the-badge&logo={logo}&logoColor={color}'
        return link(url, f'<img src="{src}" alt="{label}" />')
    nav = " · ".join(f"<strong>{name}</strong>" if lang == k else
                     link(BASE + "/zackdartdev/blob/main/" + filename(k), name) for k, name in LANGS.items())
    parts = ['<div align="center">', nav, link(SITE, image("header", t[1], "100%")), "<br/>",
             "\n".join([badge(PORT, t[50], "vercel", "d32638"), badge(SITE, "ZackLab", "vercel", "efe7da", "d32638"),
                        badge(GOTHAM, "GothamOS " + t[71], "github", "d4a64a"), badge("mailto:" + MAIL, t[14], "gmail", "9fb27c")]), "</div>"]
    def section(i, slug):
        parts.append("## " + image("title-" + slug, f"0{i} / {t[7+i]}"))
    def center(*items):
        parts.append('<p align="center">\n  ' + "\n  ".join(items) + "\n</p>")
    def card(url, slug, name, index):
        return link(url, image("project-" + slug, name + " · " + t[index], "49%"))
    section(1, "about")
    center(image("about-card", " ".join(t[15:18])))
    section(2, "wins")
    center(image("achievements", f"30+ {t[27]} · R$ 75k · 6 {t[33]} · 12 {t[36]}"))
    section(3, "projects")
    center(card(BASE+"/ffive-hub","ffive","FFive Hub",42), card(BECARE,"becare","BeCare Hub",79), card(TERRAFORM,"terraform","Terraform Hub",77), card(BASE+"/heyshu","shu","Shu Island",44),
           card(BASE+"/pulsetv","pulsetv","PulseTV",46), card(BANMYCOFFEE,"banmycoffee","BanMyCoffee",85),
           card(BASE+"/zacklab-site","zacklab","ZackLab",49), card(PORT,"portfolio",t[50],51))
    section(4,"building")
    center(card(GOTHAM,"gotham","GothamOS",53),card(SITE,"sly","Sly",55), card(BASE+"/zenith-showcase","zenith","Zenith",81), card(ADAMLET,"adamlet","Adamlet",83))
    section(5,"stack")
    center('<img src="https://skillicons.dev/icons?i=ts,js,py,react,nextjs,nodejs,tailwind,threejs,vite,kotlin,dart,git,github,githubactions,vercel,vscode&theme=dark&perline=8" alt="TypeScript, JavaScript, Python, React, Next.js, Node.js, Tailwind, Three.js, Vite, Kotlin, Dart, Git, GitHub, GitHub Actions, Vercel, VS Code" />')
    groups = [
        (59, ["Ollama","llama.cpp","Qwen","Whisper","LM Studio","OpenAI-compatible APIs" if lang=="en" else {"fr":"API compatibles OpenAI","es":"APIs compatibles con OpenAI","pt-BR":"APIs compatíveis com OpenAI","de":"OpenAI-kompatible APIs"}[lang],"RAG",t[60],"n8n"]),
        (61, ["React 19","Next.js","TypeScript","Tailwind CSS","Framer Motion","Three.js","GSAP","Vite","Radix UI"]),
        (62, ["Node.js","JavaScript","Express","Electron","Python","C#","Java","Kotlin","OkHttp","Android","Dart","Flutter"]),
        (63, ["HTTP/HTTPS","REST","JSON","WebSocket",t[70],"MCP","OAuth 2.0","HMAC-SHA256","scrypt","AES-256-GCM",t[64],t[65],"LGPD"]),
        (66, ["SQL","PostgreSQL","PL/pgSQL","Supabase","Firebase","Firestore","Excel","Power Query","Power BI","Looker Studio"]),
        (67, [t[68],"OData","BAPI","TOTVS Protheus","Senior","Tasy","4medic","ERPNext","Lean","Kanban"]),
        (69, ["Git","GitHub Actions","Vercel","VS Code","Notion"])]
    for i, names in groups:
        parts.append(f"⛩ **{t[i].upper()}**<br>\n" + " ".join(f"<kbd>{x}</kbd>" for x in names))
    section(6,"stats")
    for slug, label in zip(["stats","langs","heatmap","heatmap-3d"], [t[72],t[73],t[74],t[74]+" · 3D"]):
        center(image(slug,label))
    section(7,"contact")
    parts.extend(['<div align="center">',f'<p><em>{t[57]}</em></p>', " · ".join([link(PORT,t[50]),link(SITE,"ZackLab"),link("mailto:"+MAIL,MAIL),link(BASE+"?tab=repositories",t[58])]),"<br/><br/>",image("footer",t[56],"100%"),"</div>"])
    return "\n\n".join(parts)+"\n"


def render_stats(charts):
    # The existing chart renderer uses Brazilian Portuguese as its source locale.
    labels = catalog("stats.txt")
    src = labels["pt-BR"]
    for lang, dst in labels.items():
        pairs = dict(zip(src[1:-1], dst[1:-1]))
        pairs.update(zip(src[-1].split(), dst[-1].split()))
        pattern = re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, sorted(pairs,key=len,reverse=True))) + r")(?!\w)")
        for key, svg in charts.items():
            # Only replace visible text and tooltips. SVG attributes are language independent.
            def translate(m):
                text = pattern.sub(lambda item: pairs[item[0]], m[1])
                if lang == "en" and re.fullmatch(r"\d+,\d", text):
                    text = text.replace(",", ".")
                return ">" + text + "<"
            result = re.sub(r">([^<>]+)<", translate, svg)
            ET.fromstring(result)
            (folder(lang)/(key+".svg")).write_text(result,encoding="utf8")


if __name__ == "__main__":
    for lang, strings in catalog("translations.txt").items():
        gen_assets.render(strings,folder(lang))
        (ROOT.parent/filename(lang)).write_text(page(lang,strings),encoding="utf8")
    source = folder("pt-BR")
    render_stats({s:(source/(s+".svg")).read_text(encoding="utf8") for s in ("stats","langs","heatmap","heatmap-3d")})

