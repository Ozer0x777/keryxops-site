#!/usr/bin/env python3
"""Assemble les pages du site : chaque fichier de pages/ (métadonnées en tête, puis le contenu de <main>) est placé
dans gabarit.html. Usage : python3 construire.py (aucune dépendance). Les pages produites sont versionnées : GitHub
Pages les sert telles quelles."""
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parent
NAV = [("", "Produit"), ("demo", "Démo"), ("architecture", "Architecture"), ("installation", "Installation"),
       ("documentation", "Documentation"), ("securite", "Sécurité")]


def lire(page: pathlib.Path) -> tuple[dict[str, str], str]:
    texte = page.read_text(encoding="utf-8")
    entete = re.match(r"<!--\n(.*?)\n-->\n", texte, re.S)
    if not entete:
        raise SystemExit(f"{page.name} : métadonnées absentes")
    meta = dict(ligne.split(": ", 1) for ligne in entete.group(1).splitlines())
    return meta, texte[entete.end():]


def main() -> None:
    gabarit = (RACINE / "gabarit.html").read_text(encoding="utf-8")
    for page in sorted((RACINE / "pages").glob("*.html")):
        meta, contenu = lire(page)
        chemin = meta["chemin"]
        racine = "../" if chemin else ""
        liens = []
        for cible, titre in NAV:
            href = (racine + (cible + "/" if cible else "")) or "./"
            courant = ' aria-current="page"' if cible == chemin else ""
            liens.append(f'      <a href="{href}"{courant}>{titre}</a>')
        html = (gabarit.replace("{{nav}}", "\n".join(liens)).replace("{{titre}}", meta["titre"])
                .replace("{{description}}", meta["description"]).replace("{{contenu}}", contenu.rstrip("\n"))
                .replace("{{accueil}}", racine or "./").replace("{{racine}}", racine))
        sortie = RACINE / chemin / "index.html" if chemin else RACINE / "index.html"
        sortie.parent.mkdir(exist_ok=True)
        sortie.write_text(html, encoding="utf-8")
        print(sortie.relative_to(RACINE))


if __name__ == "__main__":
    main()
