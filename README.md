# Site KeryxOps

Site de présentation de Keryx, gestion des incidents de sécurité pour SOC Wazuh, open source :
https://github.com/Ozer0x777/keryx

Site statique (HTML et CSS), sans dépendance et sans ressource externe : ni police en ligne, ni CDN, ni mesure
d'audience, ni JavaScript.

## Pages

| Adresse | Source | Contenu |
|---|---|---|
| `/` | `pages/index.html` | Présentation, IA locale, règles de détection, sécurité, référentiels |
| `/demo/` | `pages/demo.html` | Visite guidée, de l'alerte Wazuh au retour d'expérience |
| `/architecture/` | `pages/architecture.html` | Composants, trajet d'une alerte, cloisonnement, déploiement, console et portails |
| `/installation/` | `pages/installation.html` | Installation pas à pas, branchement de Wazuh, options, IA locale |
| `/documentation/` | `pages/documentation.html` | Guides par rôle, questions fréquentes, références |
| `/securite/` | `pages/securite.html` | Garanties, modèle de menaces, vérification des images, signalement |

## Modifier une page

Les pages publiées (`index.html` et `<page>/index.html`) sont produites, ne pas les modifier à la main :

1. modifier la source dans `pages/` (en tête : titre, description et chemin), le gabarit commun dans
   `gabarit.html` (en-tête, navigation, pied de page) ou les styles dans `style.css` ;
2. lancer `python3 construire.py` (Python 3, aucune dépendance) ;
3. vérifier en local : `python3 -m http.server` puis http://localhost:8000 ;
4. commiter les sources et les pages produites : GitHub Pages sert les fichiers tels quels.

Le contenu suit la documentation du dépôt de Keryx, qui fait foi : en cas d'écart, corriger le site.

## Fichiers

| Fichier | Rôle |
|---|---|
| `style.css` | Styles, aux couleurs de l'interface de Keryx |
| `assets/logo-keryxops.svg` | Logo pour fond sombre |
| `assets/logo-keryxops-clair.svg` | Logo pour fond clair (documents, PDF) |
| `assets/icone-keryxops.svg` | Icône seule (onglet, avatar) |
| `assets/captures/` | Captures de Keryx prises sur le banc d'essai : clients, équipements et alertes fictifs |
| `assets/schemas/` | Schémas d'architecture (SVG dessinés à la main) |
| `CNAME` | Domaine du site pour GitHub Pages |

## Publication (GitHub Pages)

Source « Deploy from a branch », branche `main`, dossier `/`, domaine `keryxops.fr`, HTTPS imposé. Le DNS de
l'apex pointe vers les adresses de GitHub Pages, `www` en CNAME vers `ozer0x777.github.io`.

## Contribuer

Mêmes règles que Keryx : commits signés (`git commit -s`, DCO), messages en français.
