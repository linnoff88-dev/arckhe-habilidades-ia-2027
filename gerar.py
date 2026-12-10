"""Gera o guia estático de cada idioma (padrão ARCKHÉ AI v2) com o mesmo HTML, CSS e JavaScript.

Texto: conteudo/pt.json, en.json, es.json (mesmas chaves). Molde: conteudo/pagina.html.
Rode: python3 gerar.py  → grava guia/index.html, guia/en/index.html e guia/es/index.html.
"""
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SLUG = "habilidades-ia-2027"
REPO = f"https://github.com/linnoff88-dev/{SLUG}"
PAGE = f"https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/{SLUG}/guia/"
LANGUAGES = {"pt": "pt-BR", "en": "en", "es": "es"}
SITE = ROOT / "guia"
E = html.escape
CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
DOT = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/></svg>')


def video_markup(data, relative):
    players = []
    for suffix, size, width in (("169", "16:9", 860), ("916", "9:16", 340)):
        name = f"{SLUG}-{suffix}"
        if not (SITE / "videos" / f"{name}.mp4").is_file():
            continue
        name = relative + "videos/" + name
        label = E(data["videoTitle"]) + " — " + size
        ratio = size.replace(":", "/")
        players.append(
            f'<p><video class="video-frame" style="aspect-ratio:{ratio};max-width:{width}px" '
            f'aria-label="{label}" controls preload="none" playsinline poster="{name}.jpg">'
            f'<source src="{name}.mp4" type="video/mp4"></video></p>'
        )
    return "\n  ".join(players)


def links(items, urls):
    """[[rótulo, chave-de-url], ...] → links; a chave é trocada pelo endereço real."""
    out = []
    for label, key in items:
        url = urls.get(key, key)
        ext = url.startswith("http")
        extra = ' target="_blank" rel="noopener"' if ext else ""
        extra += " download" if key == "casos" else ""
        out.append(f'<a href="{E(url)}"{extra}>{E(label)}</a>')
    return out


def render(language, data, template):
    relative = "" if language == "pt" else "../"
    suf = "" if language == "pt" else "-" + language
    urls = {
        "repo": REPO,
        "readme": REPO + ("" if language == "pt" else f"/blob/main/README.{language}.md") + "#" + data["readmeAnchor"],
        "playbook": REPO + "/blob/main/PLAYBOOK.md",
        "piloto": REPO + "/blob/main/kit/piloto.md",
        "casos": relative + "../kit/casos.csv",
        "habilidades": "#habilidades",
        "caso": "#caso",
        "medir": "#medir",
        "claude": "https://claude.com/product/claude-code",
        "codex": "https://developers.openai.com/codex",
        "chatgpt": "https://chatgpt.com",
        "claudeai": "https://claude.ai",
        "arckhe": "https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027",
    }
    langs = []
    for code in LANGUAGES:
        path = relative + (code + "/" if code != "pt" else "") or "./"
        if code == language:
            langs.append(f'<a class="on" href="{path}" aria-current="true">{code.upper()}</a>')
        else:
            langs.append(f'<a href="{path}">{code.upper()}</a>')

    beats = data["beats"]
    manchete = (f'<span class="l">{E(beats[0])}</span> <span class="l">{E(beats[1])}</span> '
                f'<span class="l"><em>{E(beats[2])}</em></span>')
    facts = "\n      ".join(f"<li>{CHECK}<span>{E(f)}</span></li>" for f in data["facts"])
    menu = "".join(f'<a href="#{k}">{E(v)}</a>' for k, v in data["menu"])
    resumo_items = "\n    ".join(f"<li><b>{E(a)}</b>: {E(b)}</li>" for a, b in data["resumoItems"])

    quem = []
    for img, alt, title, text, usa in data["quem"]:
        quem.append(
            f'<article class="pub"><img class="quem-img" src="{relative}assets/quem-{img}.jpg" alt="{E(alt)}" '
            f'loading="lazy" width="760" height="507">\n      <h3>{E(title)}</h3>\n      <p>{E(text)}</p>\n'
            f'      <p class="usa">{E(data["usesLabel"])} <b>{E(usa)}</b></p></article>'
        )

    passos = []
    for i, step in enumerate(data["passos"], 1):
        rows = "".join(
            f'<div class="quem"><span class="tag{(" " + cls) if cls else ""}">{E(tag)}</span><p>{E(text)}</p></div>'
            for cls, tag, text in step["rows"]
        )
        passos.append(
            f'<article class="passo">\n      <header><span class="n">{i}</span><h3>{E(step["t"])}</h3></header>\n'
            f'      {rows}\n      <p class="porque"><span>{E(data["whyLabel"])}</span>{E(step["why"])}</p>\n    </article>'
        )

    skills = []
    for index, (title, exercise, proof) in enumerate(data["skills"], 1):
        skills.append(
            f'<details id="habilidade-{index}"><summary><span class="sn">{index:02d}</span>{E(title)}</summary>'
            f'<div class="skill-body"><p>{E(exercise)}</p><p class="medido"><span class="ev">{E(data["proofLabel"])}</span> {E(proof)}</p>'
            f'<label><input type="checkbox" data-skill> {E(data["done"])}</label></div></details>'
        )
    cases = [
        f'<button type="button" class="choice" data-case aria-pressed="{str(i == 0).lower()}">'
        f'{E(case[0])}</button>' for i, case in enumerate(data["scenarios"])
    ]

    questoes = []
    for i, q in enumerate(data["questions"], 1):
        blocos = []
        for b in q["blocks"]:
            corpo = "".join(f"<p>{E(p)}</p>" for p in b["p"])
            selo = f' <span class="exemplo">{E(data["exampleLabel"])}</span>' if b.get("example") else ""
            blocos.append(f'<div class="bloco"><h3>{E(b["h"])}{selo}</h3>{corpo}</div>')
        questoes.append(
            f'<div class="questao">\n  <h3 class="q-tit"><span>{i}</span>{E(q["q"])}</h3>\n'
            f'  <p class="sub">{E(q["sub"])}</p>\n  <div class="duas">\n    ' + "\n    ".join(blocos) +
            f'\n  </div>\n  <p class="analogia"><b>{E(data["analogyLabel"])}</b> {E(q["analogia"])}</p>\n  </div>'
        )

    def lista(items, sim):
        icon = CHECK if sim else DOT
        return "\n        ".join(f"<li>{icon}<div><strong>{E(a)}</strong><span>{E(b)}</span></div></li>" for a, b in items)

    steps = "\n    ".join(f"<li><p>{E(s)}</p></li>" for s in data["startSteps"])
    cards = []
    for title, text, items in data["cards"]:
        ls = " · ".join(links(items, urls))
        cards.append(f'<div class="bloco"><h3>{E(title)}</h3><p class="mut">{E(text)} {ls}</p></div>')
    faq = "\n    ".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in data["faq"])
    fecho_links = "".join(links(data["closeLinks"], urls))
    footer_links = "\n    ".join(links([["ARCKHÉ AI", "arckhe"], ["GitHub", "repo"]], urls))

    browser_data = {key: data[key] for key in ("count", "next", "allDone", "scenarios", "copied", "copyNotice",
                                               "copyError", "minutes", "themeLight", "themeDark")}
    browser_data["titles"] = [entry[0] for entry in data["skills"]]
    values = {key: E(value) for key, value in data.items() if isinstance(value, str)}
    values.update({
        "SLUG": SLUG,
        "PAGE": PAGE,
        "REPO_URL": REPO,
        "asset": relative + "assets/",
        "bannerFile": f"{relative}assets/banner{suf}.jpg",
        "gradeFile": f"{relative}assets/banner-grade{suf}.jpg",
        "ogImage": f"{PAGE}assets/banner{suf}.jpg",
        "canonical": PAGE + ("" if language == "pt" else language + "/"),
        "languages": "\n    ".join(langs),
        "manchete": manchete,
        "factList": facts,
        "menuLinks": menu,
        "resumoList": resumo_items,
        "quemCards": "\n    ".join(quem),
        "passosList": "\n    ".join(passos),
        "skillList": "\n  ".join(skills),
        "caseButtons": "".join(cases),
        "statusCase": E(data["scenarios"][0][1]),
        "textCase": E(data["scenarios"][0][2]),
        "questoes": "\n\n  ".join(questoes),
        "needList": lista(data["need"], True),
        "notList": lista(data["notPromise"], False),
        "startList": steps,
        "cardList": "\n    ".join(cards),
        "faqList": faq,
        "closeLinkList": fecho_links,
        "footerLinks": footer_links,
        "videoMarkup": video_markup(data, relative),
        "jsData": json.dumps(browser_data, ensure_ascii=False).replace("<", r"<"),
    })
    page = re.sub(r"\{\{([a-zA-Z_]+)\}\}", lambda match: values[match[1]], template)
    return page.replace('html lang="pt-BR"', f'html lang="{LANGUAGES[language]}"')


def main():
    template = (ROOT / "conteudo/pagina.html").read_text()
    base = json.loads((ROOT / "conteudo/pt.json").read_text())
    for code in LANGUAGES:
        data = json.loads((ROOT / f"conteudo/{code}.json").read_text())
        if data.keys() != base.keys() or len(data["skills"]) != 10 or len(data["scenarios"]) != 3:
            raise ValueError(f"Conteúdo incompleto: {code}")
        for key in ("beats", "facts", "quem", "passos", "questions", "need", "notPromise", "startSteps", "cards", "faq"):
            if len(data[key]) != len(base[key]):
                raise ValueError(f"{code}: '{key}' com {len(data[key])} itens; o PT tem {len(base[key])}")
        directory = SITE if code == "pt" else SITE / code
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "index.html").write_text(render(code, data, template))


if __name__ == "__main__":
    main()
