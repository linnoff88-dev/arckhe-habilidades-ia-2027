"""Gera o guia estático de cada idioma com o mesmo HTML, CSS e JavaScript."""
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SLUG = "habilidades-ia-2027"
REPO = f"https://github.com/inematds/{SLUG}"
PAGE = f"https://inematds.github.io/{SLUG}/guia/"
LANGUAGES = {"pt": "pt-BR", "en": "en", "es": "es"}
SITE = ROOT / "guia"


def video_markup(data, relative):
    players = []
    for suffix, size, width in (("169", "16:9", 850), ("916", "9:16", 340)):
        name = f"{SLUG}-{suffix}"
        if not (SITE / "videos" / f"{name}.mp4").is_file():
            continue
        name = relative + "videos/" + name
        label = html.escape(data["videoTitle"]) + " — " + size
        ratio = size.replace(":", "/")
        players.append(
            f'<p><video class="video-frame" style="aspect-ratio:{ratio};max-width:{width}px" '
            f'aria-label="{label}" controls preload="none" playsinline poster="{name}.jpg">'
            f'<source src="{name}.mp4" type="video/mp4"></video></p>'
        )
    if not players:
        return f'<p>{html.escape(data["videoPending"])}</p><a href="#caso">{html.escape(data["caseLink"])}</a>'
    return "\n  ".join(players)


def render(language, data, template):
    relative = "" if language == "pt" else "../"
    links = []
    for code, locale in LANGUAGES.items():
        current = ' class="on" aria-current="page"' if code == language else ""
        path = relative + (code + "/" if code != "pt" else "") or "./"
        links.append(f'<a href="{path}" lang="{locale}"{current}>{code.upper()}</a>')

    skills = []
    for index, (title, exercise, proof) in enumerate(data["skills"], 1):
        skills.append(
            f'<details id="habilidade-{index}"><summary>{index:02d} · {html.escape(title)}</summary>'
            f'<div class="skill-body"><p>{html.escape(exercise)}</p><p><strong>{html.escape(proof)}</strong></p>'
            f'<label><input type="checkbox" data-skill> {html.escape(data["done"])}</label></div></details>'
        )
    cases = [
        f'<button type="button" class="choice" data-case aria-pressed="{str(i == 0).lower()}">'
        f'{html.escape(case[0])}</button>' for i, case in enumerate(data["scenarios"])
    ]
    browser_data = {key: data[key] for key in ("count", "next", "allDone", "scenarios", "copied", "copyError", "minutes")}
    browser_data["titles"] = [entry[0] for entry in data["skills"]]
    values = {key: html.escape(value) for key, value in data.items() if isinstance(value, str)}
    values.update({
        "PROJETO": values["title"],
        "TAGLINE": "INEMA.CLUB",
        "META_DESCRICAO": values["lead"],
        "SLUG": SLUG,
        "REPO_URL": REPO,
        "asset": relative + "assets/",
        "videoMarkup": video_markup(data, relative),
        "languages": '<span class="lang">' + "".join(links) + "</span>",
        "skillList": "\n".join(skills),
        "caseButtons": "".join(cases),
        "statusCase": html.escape(data["scenarios"][0][1]),
        "textCase": html.escape(data["scenarios"][0][2]),
        "jsData": json.dumps(browser_data, ensure_ascii=False).replace("<", r"\u003c"),
        "pilotUrl": REPO + "/blob/main/kit/piloto.md",
        "kitPath": relative + "../kit/",
        "playbookUrl": REPO + "/blob/main/PLAYBOOK.md",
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
        directory = SITE if code == "pt" else SITE / code
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "index.html").write_text(render(code, data, template))


if __name__ == "__main__":
    main()
